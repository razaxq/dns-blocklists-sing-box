import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import build


class Tests(unittest.TestCase):
    def test_normalize(self):
        data = b'#' * 256 + b'\n127.0.0.1 a.test\n::1 b.test\n24.0.0.0.1.rpz.ip\n'
        value, count = build.normalize(data, 'hosts')
        self.assertEqual(count, 2)
        self.assertEqual(value.count(b'0.0.0.0 '), 2)
        self.assertNotIn(b'rpz.ip', value)
        with self.assertRaises(ValueError):
            build.normalize(b'<html>' + data, 'hosts')

    def test_threshold(self):
        build.validate(100, 70, 100, 30)
        build.validate(100, 69, 100, 32)
        for value in (0, 69):
            with self.assertRaises(ValueError):
                build.validate(100, value, 100, 30)

    def test_fallback(self):
        with tempfile.TemporaryDirectory() as tmp:
            cwd = Path.cwd()
            try:
                os.chdir(tmp)
                with patch('builtins.print'):
                    self.simulate()
            finally:
                os.chdir(cwd)

    def simulate(self):
        root = Path('rule-set')
        root.mkdir()
        prev = dict(source=100, output=100, last_success='2025-01-01')
        manifest = root / 'status.json'
        manifest.write_text(json.dumps({'small': prev, 'offline': prev}))
        rules = {k: dict(url=k, max_drop_pct=30) for k in ['ok', 'small', 'offline']}

        def download(args, **kwargs):
            if args[-1] == 'offline':
                raise subprocess.CalledProcessError(22, args)
            args[-2].write_bytes(b'example.test\n' * 100)

        def convert(binary, src, dest):
            dest.write_bytes(b'new')
            return 50 if src.stem == 'small' else 100

        with patch.dict(os.environ, REQUIRE_COMPLETE='1'), patch.object(
                build, 'catalog', return_value=rules), patch.object(
                build.subprocess, 'run', side_effect=download), patch.object(
                build, 'convert', side_effect=convert):
            with self.assertRaisesRegex(SystemExit, 'No fallback'):
                build.build()
            for k in rules:
                (root / (k + '.srs')).write_bytes(b'old')
            build.build()
            self.assertEqual((root / 'ok.srs').read_bytes(), b'new')
            for k in ('small', 'offline'):
                self.assertEqual((root / (k + '.srs')).read_bytes(), b'old')
                self.assertEqual(json.loads(manifest.read_text())[k]['last_success'], '2025-01-01')
            before = manifest.read_bytes()
            del rules['ok']
            with self.assertRaisesRegex(SystemExit, 'No successful'):
                build.build()
            self.assertEqual(before, manifest.read_bytes())
