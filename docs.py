"""Regenerate only the catalog tables in the two READMEs."""
import sys
from pathlib import Path
from build import catalog


def render(zh):
    group = None
    lines = []
    suffix = '_zh' if zh else ''
    for name, rule in catalog().items():
        if group != rule['group' + suffix]:
            group = rule['group' + suffix]
            lines.extend(['', '### ' + group,
                          '| 规则集 | 描述 | 下载 |' if zh else '| Rule set | Description | Download |',
                          '| :--- | :--- | :--- |'])
        src = rule['url']
        desc = rule['description' + suffix]
        path = f'razaxq/dns-blocklists-sing-box@rule-set/{name}.srs'
        raw = path.replace('@', '/')
        lines.append(f'| [`{name}.srs`]({src}) | {desc} | [CDN](https://cdn.jsdelivr.net/gh/{path}) · '
                     f'[Raw](https://raw.githubusercontent.com/{raw}) |')
    return '\n'.join(lines) + '\n\n'


for zh in (False, True):
    file = Path('README_zh.md' if zh else 'README.md')
    text = file.read_text(encoding='utf8')
    start = text.index('\n### ')
    end = text.index('\n## ', start)
    updated = text[:start] + render(zh) + text[end + 1:]
    if '--check' in sys.argv:
        if updated != text:
            raise SystemExit(f'Run python3 docs.py to refresh {file}')
    else:
        file.write_text(updated, encoding='utf8')
