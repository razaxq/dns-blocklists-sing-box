"""Convert each download in isolation. Only validated results replace existing files."""
import csv
import datetime
import json
import os
import re
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path


def catalog():
    with open('rules.tsv', encoding='utf8', newline='') as f:
        rows = list(csv.DictReader(f, delimiter='\t'))
    rules = {row['name']: row for row in rows}
    if not rules or len(rules) != len(rows):
        raise ValueError('Empty catalog or duplicate names')
    for name, row in rules.items():
        if not (re.fullmatch('[a-z0-9-]+', name) and row['url'].startswith('https://')
                and 0 <= int(row['max_drop_pct']) < 100):
            raise ValueError(name)
    return rules


def normalize(data, name):
    if len(data) < 256 or re.search(br'<(html|!doctype)', data[:512], re.I):
        raise ValueError('invalid-response')
    data = re.sub(br'(?im)^[^\r\n]*\.rpz\.ip\.?[ \t]*\r?$', b'', data)
    data = re.sub(br'(?m)^[ \t]*(127\.0\.0\.1|0\.0\.0\.0|::1|::)[ \t]+', b'0.0.0.0 ', data)
    # An exception-only AdGuard rule-set has no positive condition and fails
    # to load. Make a positive matcher for use in an earlier allow rule.
    if name.startswith('hagezi-allowlist-'):
        if any(line.strip() and not line.startswith((b'!', b'#', b'['))
               and not re.fullmatch(br'@@\|\|[a-zA-Z0-9*_.-]+\^?', line)
               for line in data.splitlines()):
            raise ValueError('unexpected-allowlist-format')
        data = re.sub(br'(?m)^@@', b'', data)
    count = sum(1 for line in data.splitlines()
                if line.strip() and not line.lstrip().startswith((b'#', b'!', b'[')))
    # 1.14 logs its parsed count only if it ignored at least one line.
    # This unsupported header is excluded from both the source and accepted counts.
    return b'[Adblock Plus]\n' + data, count


def verify_suffixes(binary, dest, data):
    # The CLI exits successfully even when nothing matched. Inspect its output.
    sample = re.search(br'(?m)^\|\|([a-zA-Z0-9_.-]+)\^\r?$', data)
    if not sample:
        raise ValueError('missing-suffix')
    suffix = sample[1].decode('ascii')
    for host, expected in [('probe.' + suffix, True), ('probe.' + suffix + '.invalid', False)]:
        run = subprocess.run([binary, 'rule-set', 'match', '-f', 'binary', dest, host],
                             capture_output=True, timeout=60)
        if run.returncode or (b'match rules.' in run.stderr + run.stdout) != expected:
            raise ValueError('suffix-match-failed')


def convert(binary, src, dest):
    run = subprocess.run([binary, 'rule-set', 'convert', '--type', 'adguard',
                          '-o', dest, src], stderr=subprocess.PIPE, timeout=180)
    match = re.search(br'parsed rules: (\d+)/\d+', run.stderr)
    if run.returncode or not dest.is_file() or dest.stat().st_size < 5:
        raise ValueError('conversion-or-count-failed')
    # Actually load the result. A valid SRS header can still hide invalid rules.
    check = subprocess.run([binary, 'rule-set', 'match', '-f', 'binary', dest,
                            'validation.invalid'], capture_output=True, timeout=60)
    if check.returncode:
        raise ValueError('unreadable-output')
    if match:
        return int(match[1])
    # Standard domain lists have no summary, but support decompilation.
    result = subprocess.run([binary, 'rule-set', 'decompile', '-o', src, dest],
                            capture_output=True, timeout=90)
    if result.returncode:
        raise ValueError('unknown-count')
    return sum(len(value) if isinstance(value, list) else 1
               for rule in json.loads(src.read_bytes())['rules']
               for key, value in rule.items()
               if key in ('domain', 'domain_suffix', 'domain_keyword', 'domain_regex'))


def validate(source, output, previous, limit):
    if min(source, output) <= 0:
        raise ValueError('empty')
    if output * 100 < previous * (100 - limit):
        raise ValueError(f'drop-{previous}-to-{output}')


def build():
    rules = catalog()
    root = Path('rule-set')
    root.mkdir(exist_ok=True)
    manifest = root / 'status.json'
    previous = json.loads(manifest.read_text()) if manifest.exists() else {}
    today = datetime.datetime.now(datetime.timezone.utc).date().isoformat()
    with tempfile.TemporaryDirectory(dir=root, prefix='.tmp-') as tmp:
        def worker(name):
            src = Path(tmp, name + '.txt')
            dest = src.with_suffix('.srs')
            rule = rules[name]
            old = previous.get(name, {})
            try:
                subprocess.run(['curl', '-fsSL', '--compressed', '--retry', '3',
                                '--retry-delay', '2', '--connect-timeout', '10',
                                '--max-time', '180', '-A', 'Mozilla/5.0 (dns-blocklists-sing-box)',
                                '-o', src, rule['url']], check=True, timeout=750)
                data, source = normalize(src.read_bytes(), name)
                src.write_bytes(data)
                output = convert('./sing-box', src, dest)
                if name.startswith('hagezi-allowlist-') or name in (
                        'hagezi-abused-tlds-adblock', 'hagezi-abused-tlds-aggressive'):
                    if source != output:
                        raise ValueError('partial-suffix-conversion')
                    verify_suffixes('./sing-box', dest, data)
                validate(source, output, old.get('output', 0), int(rule['max_drop_pct']))
                return dict(source=source, output=output, last_success=today)
            except (ValueError, subprocess.CalledProcessError, subprocess.TimeoutExpired) as exc:
                reason = str(exc) if isinstance(exc, ValueError) else 'download-or-timeout'
                print(f'::warning::{name}: {reason}', flush=True)
                return dict(old, error=reason)

        with ThreadPoolExecutor(int(os.getenv('PARALLEL_JOBS', '8'))) as pool:
            status = dict(zip(rules, pool.map(worker, rules)))
        failed = [k for k, v in status.items() if 'error' in v]
        if len(failed) == len(rules):
            raise SystemExit('No successful conversions')
        missing = [k for k in failed if not (root / (k + '.srs')).is_file()
                   or not (root / (k + '.srs')).stat().st_size]
        if missing and os.getenv('REQUIRE_COMPLETE') == '1':
            raise SystemExit(f'No fallback available for {missing}')
        for name in rules:
            if name not in failed:
                Path(tmp, name + '.srs').replace(root / (name + '.srs'))
        staged = Path(tmp, 'status.json')
        staged.write_text(json.dumps(status, indent=2, sort_keys=True) + '\n')
        staged.replace(manifest)
        report(status, today, failed, missing)


def report(status, today, failed, missing):
    successful = {k: v for k, v in status.items() if k not in failed}
    lines = [f'Updated {len(successful)}/{len(status)} on {today} UTC', '',
             'Output counts standard domain entries or accepted filter lines, including exceptions.', '',
             '| Rule | Source | Output | Conversion |', '| --- | ---: | ---: | ---: |']
    total = {key: sum(v[key] for v in successful.values()) for key in ('source', 'output')}
    for k, row in [*sorted(successful.items()), ('Total', total)]:
        label = '**Total**' if k == 'Total' else f'`{k}.srs`'
        src, dst = row['source'], row['output']
        lines.append(f'| {label} | {src} | {dst} | {dst/src:.2%} |')
    if failed:
        lines.extend(['', '### Failed today', '', '| Rule | Reason | Last success (UTC) |',
                      '| --- | --- | --- |'])
        for k in failed:
            last = 'missing' if k in missing else status[k].get('last_success', 'unknown')
            lines.append(f"| `{k}.srs` | {status[k]['error']} | {last} |")
    Path(os.getenv('RELEASE_BODY', 'conversion-stats.md')).write_text('\n'.join(lines) + '\n')
    print(lines[0])


if __name__ == '__main__':
    build()
