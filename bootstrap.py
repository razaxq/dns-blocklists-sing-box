"""Import counts once when upgrading a branch without status.json."""
import json
import re
import sys
from pathlib import Path

from build import catalog

body = sys.stdin.read()
date = re.search(r'Updated on: (\d{4}-\d{2}-\d{2}) UTC', body)[1]
status = {}
for name, src, dst in re.findall(r'\| `([\w-]+)\.srs` \| (\d+) \| (\d+) \|', body):
    status[name] = dict(source=int(src), output=int(dst), last_success=date)
failed = set(re.findall(r'`([\w-]+)\.srs`', body.partition('### Failed today')[2]))
if not status or set(catalog()) - status.keys() - failed:
    raise SystemExit('Incomplete baseline in previous release')
Path('rule-set/status.json').write_text(json.dumps(status))
