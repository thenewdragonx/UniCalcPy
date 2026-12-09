"""Проверка удерживаемой Python-памяти после сборки мусора (не RSS)."""
import gc, time, tracemalloc
from universalcalculator.core import evaluate
from universalcalculator.programmer import evaluate_integer
tracemalloc.start(); start=time.monotonic()
for batch in range(5):
    for i in range(10000):
        assert evaluate(f'{i}+0.125') == f'{i}.125'
        assert evaluate_integer(f'{i} XOR 123') == i^123
    gc.collect()
    print(batch+1, *tracemalloc.get_traced_memory())
print('seconds', round(time.monotonic()-start,3))
