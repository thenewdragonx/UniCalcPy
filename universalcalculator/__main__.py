"""Запуск пакета или файла напрямую из Qt Creator."""
if __package__ in (None, ''):
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from universalcalculator.gui import main

if __name__ == '__main__':
    raise SystemExit(main())
