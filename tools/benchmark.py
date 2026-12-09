import time, tracemalloc, json
from universalcalculator.core import evaluate
from universalcalculator.programmer import evaluate_integer
cases={'decimal':lambda:evaluate('(123.45+6.78)*9/3'), 'science':lambda:evaluate('sin(30)+sqrt(2)'), 'integer':lambda:evaluate_integer('(12345 XOR 6789)<<2')}
for name,fn in cases.items():
 t=time.perf_counter()
 for _ in range(20000): fn()
 elapsed=time.perf_counter()-t
 tracemalloc.start()
 for _ in range(2000): fn()
 current,peak=tracemalloc.get_traced_memory(); tracemalloc.stop()
 print(name,round(elapsed,4),current,peak)
