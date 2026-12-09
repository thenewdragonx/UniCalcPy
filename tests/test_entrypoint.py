import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# Изолированная заглушка GUI проверяет именно разрешение пакета и код выхода.
CODE = '''import runpy, sys, types
stub = types.ModuleType('universalcalculator.gui')
stub.main = lambda: 23
sys.modules[stub.__name__] = stub
'''

class EntrypointTests(unittest.TestCase):
    def test_direct(self):
        with tempfile.TemporaryDirectory() as cwd:
            result = subprocess.run([sys.executable, '-I', '-c', CODE + '\nrunpy.run_path(sys.argv[1], run_name="__main__")', str(ROOT/'universalcalculator/__main__.py')], cwd=cwd, capture_output=True, timeout=15)
            self.assertEqual(result.returncode, 23, result.stderr.decode(errors='replace'))
    def test_module(self):
        result = subprocess.run([sys.executable, '-I', '-c', CODE + '\nsys.path.insert(0, sys.argv[1]); runpy.run_module("universalcalculator", run_name="__main__")', str(ROOT)], capture_output=True, timeout=15)
        self.assertEqual(result.returncode, 23, result.stderr.decode(errors='replace'))
