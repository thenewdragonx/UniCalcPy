"""Регрессии проверки целостности пакетов."""
import base64
import hashlib
import tempfile
import unittest
import warnings
import zipfile
from pathlib import Path
from tools.verify_wheels import read_wheel, main

class WheelTests(unittest.TestCase):
    def make(self, path, payload=b'x\n', corrupt=False, duplicate=False):
        digest = base64.urlsafe_b64encode(hashlib.sha256(payload).digest()).decode().rstrip('=')
        with zipfile.ZipFile(path, 'w') as z:
            z.writestr('pkg/a.py', b'bad' if corrupt else payload)
            if duplicate:
                with warnings.catch_warnings():
                    warnings.simplefilter('ignore', UserWarning)
                    z.writestr('pkg/a.py', payload)
            z.writestr('pkg.dist-info/RECORD', f'pkg/a.py,sha256={digest},{len(payload)}\npkg.dist-info/RECORD,,\n')
    def test_normalization(self):
        with tempfile.TemporaryDirectory() as d:
            a,b = Path(d)/'a.whl',Path(d)/'b.whl'
            self.make(a); self.make(b,b'x\r\n')
            main([a,b])
    def test_corruption(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'a.whl'; self.make(p,corrupt=True)
            with self.assertRaises(ValueError): read_wheel(p)
    def test_duplicate(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'a.whl'; self.make(p,duplicate=True)
            with self.assertRaises(ValueError): read_wheel(p)
    def test_difference(self):
        with tempfile.TemporaryDirectory() as d:
            a,b=Path(d)/'a.whl',Path(d)/'b.whl'
            self.make(a); self.make(b,b'y\n')
            with self.assertRaises(ValueError): main([a,b])

    def test_unsafe_paths(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)/'a.whl'
            for name in ('../escape.py', '/absolute.py', 'pkg/../a.py', 'C:/a.py', 'pkg\\a.py', 'pkg//a.py'):
                with self.subTest(name=name):
                    self.make(p)
                    with zipfile.ZipFile(p, 'a') as z:
                        z.writestr(name, b'x')
                    with self.assertRaisesRegex(ValueError, 'Unsafe ZIP member'):
                        read_wheel(p)
