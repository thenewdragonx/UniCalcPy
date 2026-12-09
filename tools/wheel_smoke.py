"""Проверка установленного пакета вне дерева исходников."""
import os
import tempfile
import subprocess
import sys

CODE = '''
from importlib.metadata import version
from pathlib import Path
from PyQt6.QtWidgets import QApplication
from PyQt6.QtGui import QIcon
import universalcalculator as package
from universalcalculator.gui import MainWindow
assert version('universalcalculator') == package.__version__
app = QApplication([])
window = MainWindow()
try:
    for path in sorted(Path(package.__file__).with_name('icons').glob('*.svg')):
        assert not QIcon(str(path)).pixmap(32, 32).isNull(), str(path)
    assert len(list(Path(package.__file__).with_name('icons').glob('*.svg'))) == 10
    window.expression.setText('2+3*4')
    window.compute_expression()
    assert window.result.text() == '14'
finally:
    window.close()
'''
if __name__ == '__main__':
    env = os.environ.copy()
    env.pop('PYTHONPATH', None)
    env['QT_QPA_PLATFORM'] = 'offscreen'
    with tempfile.TemporaryDirectory() as directory:
        subprocess.run([sys.executable, '-I', '-c', CODE], cwd=directory, env=env, check=True)
