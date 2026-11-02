"""核对令牌来源、压缩证据与内部链接；可选用原APK核指纹。"""
import argparse
import gzip
import hashlib
import json
import re
import zipfile
from pathlib import Path
from urllib.parse import unquote


def read_json(path):
    raw = path.read_bytes()
    return json.loads(gzip.decompress(raw) if path.suffix == '.gz' else raw)


def verify(root, apk=None):
    errors=[]
    def check(condition, message):
        if not condition:
            errors.append(message)
    tokens=read_json(root/'tokens/mijia-hyperos.tokens.json')
    bundle=read_json(root/'evidence/bundle-design-values.json.gz')
    modules={m['path']:m for m in bundle['modules']}
    check(tokens['source']['bundleSha256']==bundle['bundleSha256'],'令牌与SDK证据指纹不同')
    for group in tokens['groups'].values():
        origin=modules[group['sourceModule']]['tokenExports']
        check(group['tokens'] in origin.values(),'令牌未完整对应原静态表 '+group['sourceModule'])
    colors=tokens['groups']['color']['tokens']
    for name,pair in colors.items():
        check(set(pair['$dynamicColor'])=={'light','dark'},'浅深配对不完整 '+name)
        for value in pair['$dynamicColor'].values():
            check(bool(re.fullmatch(r'#[0-9a-fA-F]{8}',value)),'RGBA无效 '+name)
    css=(root/'tokens/mijia-hyperos.css').read_text(encoding='utf-8')
    for name,pair in colors.items():
        var='--mj-'+re.sub(r'(?<!^)(?=[A-Z])','-',name).lower()
        for value in pair['$dynamicColor'].values():
            check(f'{var}: {value};' in css,'CSS缺少实际令牌值 '+name)
    native=read_json(root/'evidence/android-resources.json.gz')
    check(native['colorEncoding'].startswith('#AARRGGBB'),'原生ARGB编码声明缺失')
    rows=native['records']
    check(any(r['id']=='0x7f0a1581' and r.get('value')=='20.000000dip' for r in rows),'原生首页圆角证据未对应')
    check(any(r['qualifier']=='night' for r in rows),'夜间配置丢失')
    check(any(r['qualifier']=='sw600dp' for r in rows),'大屏配置丢失')
    check(any(r.get('dataType')==1 and 'reference' in r for r in rows),'alias引用丢失')
    xml=read_json(root/'evidence/android-xml-design.json.gz')
    check(not xml['failures'],'二进制XML存在解析失败')
    paths={r['path'] for r in xml['records']}
    check({'r/a2/a94.xml','r/a2/a8y.xml'} <= paths,'首页调用链布局缺失')
    manifest=read_json(root/'evidence/manifest.json')
    for name,entry in manifest['files'].items():
        raw=(root/'evidence'/name).read_bytes()
        check(hashlib.sha256(raw).hexdigest()==entry['sha256'],'证据摘要不匹配 '+name)
    links=0
    for path in root.rglob('*.md'):
        text=path.read_text(encoding='utf-8')
        refs=re.findall(r'\]\(([^\n]+?)\)',text)+re.findall(r'^\[[^\]]+\]:\s*(\S+)',text,re.M)
        for ref in refs:
            ref=ref.strip('<>').split(' "')[0]
            if re.match(r'^[a-zA-Z][\w+.-]*:',ref) or ref.startswith('#'):
                continue
            links+=1
            check((path.parent/unquote(ref.split('#')[0])).exists(),f'无效相对链接 {path.name}: {ref}')
    if apk:
        with apk.open('rb') as f:
            check(hashlib.file_digest(f,'sha256').hexdigest()==native['source']['sha256'],'原APK摘要不同')
        with zipfile.ZipFile(apk) as z:
            raw=z.read('assets/plugin_rn_sdk/sdk.bundle')
            check(hashlib.sha256(raw).hexdigest()==bundle['bundleSha256'],'原bundle换行/字节摘要不同')
    motion_path=root/'tokens/mijia-hyperos.motion.json'
    if motion_path.exists():
        motion=read_json(motion_path)
        check(motion['source']['bundleSha256']==bundle['bundleSha256'],'动效来源bundle摘要不同')
        ids=[p['id'] for p in motion['presets']]
        check(len(ids)==len(set(ids)),'动效preset身份重复')
        for preset in motion['presets']:
            check(preset['classification'] in {'apk-hyperos-plugin-implementation','bundled-third-party-navigation-default','engineering-adaptation'},'动效来源层缺失')
            for track in preset.get('tracks',[]):
                config=track.get('animation',{})
                if config.get('kind')=='timing':
                    check(isinstance(config.get('durationMs'),(int,float)) and config['durationMs']>=0,'无效timing时长')
        layout=read_json(root/'tokens/layout-rules.json')
        check(layout['officialAndroidReference']['units'].startswith('dp'),'系统断点单位丢失')
        report=read_json(root/'evidence/motion-lab-report.json')
        check(report.get('passed') is True,'动效布局实验未通过')
        for item in report.get('results',[]):
            check(not item.get('errors') and not item.get('network'),'实验有错误或外网请求')
            for boundary in item.get('boundaries',[]):
                check(boundary['docOverflow']==0 and boundary['lastBottom']<=boundary['footerTop']+1,'内容被页脚遮住或溢出')
    catalog_path=root/'evidence/hyperos-component-catalog.json'
    if catalog_path.exists():
        catalog=read_json(catalog_path)
        check(catalog['source']['bundleSha256']==bundle['bundleSha256'],'组件目录来源不同')
        check(len(catalog['entries'])==catalog['counts']['rootExports'],'公开导出数量与目录不符')
    if errors:
        raise SystemExit('\n'.join(errors))
    print(json.dumps({'passed':True,'tokenGroups':{k:len(v['tokens']) for k,v in tokens['groups'].items()},'androidRecords':len(rows),'xmlFiles':len(paths),'relativeLinks':links,'originalApkChecked':bool(apk)},ensure_ascii=False))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1])
    parser.add_argument('--apk',type=Path)
    args=parser.parse_args()
    verify(args.root,args.apk)
