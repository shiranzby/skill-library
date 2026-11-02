"""只读提取 APK 的设计资源事实，不运行 APK、不导出凭据或图片。"""
import argparse
import hashlib
import json
import re
import zipfile
from collections import Counter
from pathlib import Path

from androguard.core.apk import APK
from androguard.core.axml import AXMLPrinter
from loguru import logger


def dump(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def extract(apk_path, output, bundle_output=None):
    logger.remove()
    output.mkdir(parents=True, exist_ok=True)
    apk = APK(str(apk_path))
    resources = apk.get_android_resources()
    resources._analyse()
    package = apk.get_package()
    source = {
        'package': package,
        'versionName': apk.get_androidversion_name(),
        'versionCode': apk.get_androidversion_code(),
        'minSdk': apk.get_min_sdk_version(),
        'targetSdk': apk.get_target_sdk_version(),
        'sha256': hashlib.file_digest(apk_path.open('rb'), 'sha256').hexdigest(),
        'bytes': apk_path.stat().st_size,
        'extractor': 'androguard 4.1.4',
    }
    rows = []
    for kind in ('color', 'dimen', 'integer', 'bool', 'fraction', 'style'):
        for name, rid in sorted(resources.resource_keys[package].get(kind, {}).items()):
            for config, entry in resources.get_res_configs(rid):
                row = {'type': kind, 'name': name, 'id': f'0x{rid:08x}', 'qualifier': config.get_qualifier() or 'default'}
                if entry.is_complex():
                    row['parent'] = f'0x{entry.item.id_parent:08x}'
                    row['items'] = [{'attributeId': f'0x{k:08x}', 'dataType': v.data_type, 'rawData': f'0x{v.data:08x}', 'value': v.format_value()} for k, v in entry.item.items]
                else:
                    row.update(dataType=entry.key.data_type, rawData=f'0x{entry.key.data:08x}', value=entry.key.format_value())
                    # Keep aliases as aliases. A flattened default can destroy night/size resolution.
                    if entry.key.data_type == 1:
                        row['reference'] = resources.get_resource_xml_name(entry.key.data) or f'0x{entry.key.data:08x}'
                rows.append(row)
    dump(output / 'android-resources.json', {'source': source, 'colorEncoding': '#AARRGGBB (Android), not CSS #RRGGBBAA', 'records': rows})
    archive = zipfile.ZipFile(apk_path)
    modules = []
    bundle = archive.read('assets/plugin_rn_sdk/sdk.bundle').decode('utf-8')
    if bundle_output:
        bundle_output.parent.mkdir(parents=True, exist_ok=True)
        bundle_output.write_bytes(bundle.encode('utf-8'))
    for match in re.finditer(r'},\s*(\d+),\s*(\[[^\n]*?\]),\s*"([^"\n]+)"\);', bundle):
        modules.append({'id': int(match[1]), 'path': match[3], 'endLine': bundle.count('\n', 0, match.start()) + 1})
    dump(output / 'bundle-modules.json', {'bundleSha256': hashlib.sha256(bundle.encode()).hexdigest(), 'modules': modules})
    # Only structural design values. No application text, vector paths or binary assets.
    xml_records, failures = [], []
    design_attrs = re.compile(r'(?:color|Color|[Rr]adius|[Ww]idth|[Hh]eight|padding|margin|[Aa]lpha|[Dd]uration|[Oo]ffset|[Ss]ize|[Ss]troke|[Ee]levation|[Ii]nterpolator|[Ss]cale|[Rr]otation|[Tt]ranslat|[Ff]ill|[Ff]ont|[Tt]extStyle|[Gg]ravity|[Ww]eight)')
    for info in archive.infolist():
        # Resource shrinking may rename res/ to r/. Do not assume archive prefixes.
        if info.filename.startswith('assets/') or info.filename == 'AndroidManifest.xml' or not info.filename.endswith('.xml'):
            continue
        try:
            raw = archive.read(info)
            root = AXMLPrinter(raw).get_xml_obj()
            if root is None:
                raise ValueError('no XML tree')
            nodes = []
            for index, node in enumerate(root.iter()):
                attrs = {k.split('}')[-1]: v for k, v in node.attrib.items() if design_attrs.search(k.split('}')[-1]) and not k.endswith('pathData')}
                if attrs:
                    nodes.append({'index': index, 'tag': str(node.tag).split('}')[-1], 'attributes': attrs})
            if nodes:
                xml_records.append({'path': info.filename, 'root': str(root.tag), 'nodes': nodes})
        except Exception as exc:
            failures.append({'path': info.filename, 'error': type(exc).__name__})
    dump(output / 'android-xml-design.json', {'source': source, 'records': xml_records, 'failures': failures})
    fonts = [{'path': x.filename, 'bytes': x.file_size} for x in archive.infolist() if x.filename.endswith(('.ttf', '.otf'))]
    configs = {}
    for path in ('assets/plugin_rn_sdk/project.json', 'assets/plugin_rn_sdk/raw/miotsdk_package.json', 'assets/room_background_config.json'):
        configs[path] = json.loads(archive.read(path))
    card_config = json.loads(archive.read('assets/mijia-card-config.json'))
    # Model allow/block lists are not universal protocol rules; keep only schema facts.
    card_summary = {key: {'requires': val.get('requires'), 'specs': val.get('specs'), 'keys': sorted(val)} for key, val in card_config.items() if isinstance(val, dict)}
    summary = {'source': source, 'archiveEntries': len(archive.infolist()), 'resourcesByType': dict(Counter(r['type'] for r in rows)), 'xmlFilesWithDesignValues': len(xml_records), 'xmlFailures': failures, 'metroModules': len(modules), 'fonts': fonts, 'configs': configs, 'cardCapabilitySchema': card_summary}
    dump(output / 'extraction-summary.json', summary)
    print(json.dumps({k: summary[k] for k in ('source', 'resourcesByType', 'xmlFilesWithDesignValues', 'metroModules')}, ensure_ascii=False))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('apk', type=Path)
    parser.add_argument('--output', required=True, type=Path)
    parser.add_argument('--bundle-output', type=Path, help='仅本地研究；勿将还原代码作为技能资产发布')
    args = parser.parse_args()
    extract(args.apk, args.output, args.bundle_output)
