"""Проверка необходимых, но не достаточных условий выпуска."""
import sys
import importlib.util
from pathlib import Path
root=Path(__file__).resolve().parents[1]
checks={
 'Python 3.13':sys.version_info[:2]==(3,13),
 'PyQt6':importlib.util.find_spec('PyQt6') is not None,
 'Bundled glossy icons and license':all((root/'universalcalculator/icons'/f'{name}.svg').is_file() for name in ('clear','quit','copy','paste','compute','about','mode0','mode1','angle0','angle1')) and (root/'universalcalculator/icons/LICENSE.txt').is_file(),
}
for name, ok in checks.items(): print(f'{name}: {"OK" if ok else "MISSING"}')
print('Manual provenance, GUI and packaging verification also required.')
sys.exit(0 if all(checks.values()) else 1)
