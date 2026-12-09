"""Проверка необходимых, но не достаточных условий выпуска."""
import sys
import importlib.util
from pathlib import Path
root=Path(__file__).resolve().parents[1]
checks={
 'Python 3.14':sys.version_info[:2]==(3,14),
 'PyQt6':importlib.util.find_spec('PyQt6') is not None,
 'Oxygen assets and license candidates':bool(list(root.glob('universalcalculator/**/oxygen/**/*.png'))) and bool(list(root.glob('**/oxygen/**/LICENSE*'))),
}
for name, ok in checks.items(): print(f'{name}: {"OK" if ok else "MISSING"}')
print('Manual provenance, GUI and packaging verification also required.')
sys.exit(0 if all(checks.values()) else 1)
