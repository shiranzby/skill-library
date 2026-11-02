"""验证功能目录、调用索引与证据完整性；不连接设备或云账户。"""
import argparse
import gzip
import hashlib
import json
import re
from pathlib import Path
from urllib.parse import unquote


def read(path):
    raw=path.read_bytes()
    return json.loads(gzip.decompress(raw) if path.suffix=='.gz' else raw)


def verify(root):
    index=read(root/'evidence/sdk-calls.json.gz')
    assert index['bundleSha256']=='2e210a8c0bb35039be8f01192d45b1059455fd3c352ffacf8e02a278714c6c72'
    assert index['callSites']==len(index['calls'])
    assert index['distinctEndpoints']==len({c['endpoint'] for c in index['calls'] if c['endpoint']})
    expected={'/miotspec/prop/get','/miotspec/prop/set','/miotspec/action','/appgateway/miot/appsceneservice/AppSceneService/RunScene','/appgateway/miot/appsceneservice/AppSceneService/Edit','/appgateway/miot/appsceneservice/AppSceneService/SetSceneStatus'}
    assert expected<={c['endpoint'] for c in index['calls'] if c['endpoint']}
    assert any(c['bridgeFamily']=='MIOTSystem' and c['callee'].endswith('.scanCode') for c in index['calls'])
    assert all('lexicalFunction' in c and 'method' not in c for c in index['calls'])
    catalog=read(root/'evidence/capability-catalog.json')
    ids=[c['id'] for c in catalog['capabilities']]
    assert len(ids)==len(set(ids))
    for item in catalog['capabilities']:
        assert (root/item['reference']).is_file(),item['id']
        assert item['runtimeVerification']=='not-performed-in-this-research'
        assert item['projectImplementation']=='not-asserted-by-generic-skill'
    links=0
    for path in root.rglob('*.md'):
        txt=path.read_text(encoding='utf-8')
        for ref in re.findall(r'\]\(([^\n]+?)\)',txt):
            if re.match(r'^[a-zA-Z][\w+.-]*:',ref) or ref.startswith('#'):
                continue
            links+=1
            assert (path.parent/unquote(ref.split('#')[0])).exists(),f'{path.name}: {ref}'
    manifest=read(root/'evidence/manifest.json')
    for name,entry in manifest['files'].items():
        assert hashlib.sha256((root/'evidence'/name).read_bytes()).hexdigest()==entry['sha256'],name
    print(json.dumps({'passed':True,'capabilities':len(ids),'callSites':index['callSites'],'endpoints':index['distinctEndpoints'],'internalLinks':links,'deviceOrCloudRequests':0}))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1])
    verify(parser.parse_args().root)
