"""将静态事实表转换为可复用的米家 HyperOS JSON / CSS / Rust 令牌。"""
import argparse
import json
import re
from pathlib import Path


def kebab(value):
    return re.sub(r'(?<!^)(?=[A-Z])', '-', value).lower()


def export(evidence, output, apk_version, sdk_api_level):
    data = json.loads(evidence.read_text(encoding='utf-8'))
    modules = {m['path']: m for m in data['modules']}
    base = 'node_modules/mhui-rn/dist/hyperOS/styles/'
    specs = [('color', 'color/colorToken.js', 'defaultColorToken'), ('radius', 'radius/index.js', 'radiusToken'), ('space', 'space/index.js', 'spaceToken'), ('typography', 'fonts/fonts/tokenFontDefault.js', 'default')]
    result = {'schemaVersion': 1, 'source': {'apkVersion': apk_version, 'sdkApiLevel': sdk_api_level, 'bundleSha256': data['bundleSha256']}, 'units': {'color': '#RRGGBBAA', 'dimension': 'React Native logical unit; CSS px and Rust DIP are adaptation starting points', 'lineHeight': 'absolute logical unit'}, 'groups': {}}
    for group, suffix, key in specs:
        m = modules[base + suffix]
        result['groups'][group] = {'sourceModule': m['path'], 'sourceLines': [m['startLine'], m['endLine']], 'tokens': m['tokenExports'][key]}
    output.mkdir(parents=True, exist_ok=True)
    (output/'mijia-hyperos.tokens.json').write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    css = [f'/* 从 APK {apk_version} 提取；RN 逻辑单位映射 px 是适配起点。非官方发布的 Web 主题。 */']
    for mode, selector in [('light', ':root, [data-mijia-theme="light"]'), ('dark', '[data-mijia-theme="dark"]')]:
        css += [selector + ' {', '  color-scheme: '+mode+';']
        for name, token in result['groups']['color']['tokens'].items():
            css.append(f'  --mj-{kebab(name)}: {token["$dynamicColor"][mode]};')
        css.append('}')
    css.append(':root {')
    for group in ('radius', 'space'):
        for name, value in result['groups'][group]['tokens'].items():
            css.append(f'  --mj-{group}-{kebab(name)}: {value}px;')
    for name, value in result['groups']['typography']['tokens'].items():
        stem='--mj-'+kebab(name)
        css += [f'  {stem}-size: {value["fontSize"]}px;', f'  {stem}-line-height: {value["lineHeight"]}px;']
        if 'fontWeight' in value:
            css.append(f'  {stem}-weight: {value["fontWeight"]};')
    css.append('}')
    (output/'mijia-hyperos.css').write_text('\n'.join(css)+'\n', encoding='utf-8')
    rust = [f'//! 从 APK {apk_version} 提取。尺寸为适配起点；不绑定具体 Rust UI 库。', '#[derive(Clone, Copy, Debug, PartialEq, Eq)]', 'pub struct ThemeColor { pub light: u32, pub dark: u32 }', '/// 颜色整数编码 0xRRGGBBAA；传入 Win32/D2D 前按其格式显式转换。', 'pub const fn rgba(value: u32) -> [u8; 4] { value.to_be_bytes() }', '#[derive(Clone, Copy, Debug)]', 'pub struct Typography { pub size: f32, pub line_height: f32, pub family: &\'static str, pub weight: Option<u16> }']
    for name, value in result['groups']['color']['tokens'].items():
        pair=value['$dynamicColor']; ident=kebab(name).replace('-', '_').upper()
        rust.append(f'pub const {ident}: ThemeColor = ThemeColor {{ light: 0x{pair["light"][1:]}, dark: 0x{pair["dark"][1:]} }};')
    for group in ('radius', 'space'):
        for name, value in result['groups'][group]['tokens'].items():
            ident=group.upper()+'_'+kebab(name).replace('-', '_').upper()
            rust.append(f'pub const {ident}: f32 = {value}.0;')
    for name, value in result['groups']['typography']['tokens'].items():
        ident=kebab(name).replace('-', '_').upper()
        weight=f'Some({value["fontWeight"]})' if 'fontWeight' in value else 'None'
        rust.append(f'pub const {ident}: Typography = Typography {{ size: {value["fontSize"]}.0, line_height: {value["lineHeight"]}.0, family: "{value["fontFamily"]}", weight: {weight} }};')
    (output/'mijia-hyperos.rs').write_text('\n'.join(rust)+'\n', encoding='utf-8')
    print(json.dumps({key: len(val['tokens']) for key, val in result['groups'].items()}))


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('evidence', type=Path, help='extract_bundle.cjs 的 bundle-design-values.json')
    parser.add_argument('--output', required=True, type=Path)
    parser.add_argument('--apk-version', required=True)
    parser.add_argument('--sdk-api-level', required=True, type=int)
    args=parser.parse_args()
    export(args.evidence, args.output, args.apk_version, args.sdk_api_level)
