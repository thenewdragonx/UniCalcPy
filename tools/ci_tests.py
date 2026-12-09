"""Строгий запуск регрессий: пропуски в CI считаются ошибкой."""
import os
import sys
import unittest
from pathlib import Path

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root))
os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
suite = unittest.defaultTestLoader.discover(str(root / 'tests'))
result = unittest.TextTestRunner(verbosity=2).run(suite)
if result.skipped:
    print(f'Недопустимые пропуски: {len(result.skipped)}', file=sys.stderr)
sys.exit(0 if result.wasSuccessful() and result.testsRun >= 48 and not result.skipped else 1)
