"""Детерминированные нагрузочные и регрессионные проверки."""
import concurrent.futures
import decimal
import json
import math
import random
import tempfile
import unittest
from pathlib import Path
from universalcalculator.core import evaluate, CalculatorError
from universalcalculator.programmer import evaluate_integer
from universalcalculator.state import State

class StressTests(unittest.TestCase):
    def test_threads(self):
        def worker(seed):
            rng = random.Random(seed)
            with decimal.localcontext() as ctx:
                ctx.prec = 3 + seed
                for _ in range(500):
                    a,b = rng.randrange(100000),rng.randrange(100000)
                    self.assertEqual(decimal.Decimal(evaluate(f'{a}*{b}+0.125')), decimal.Decimal(f'{a*b}.125'))
                    self.assertEqual(evaluate_integer(f'{a} XOR {b}'), a^b)
                    self.assertEqual(ctx.prec,3+seed)
        with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
            list(pool.map(worker, range(8)))

    def test_fuzz(self):
        rng = random.Random(801)
        for _ in range(10000):
            expr = ''.join(rng.choices('0123456789ABCDEF+-*/%&|^~!().<> xyz\x00π', k=rng.randrange(1,100)))
            for fn in (evaluate, evaluate_integer):
                try:
                    result = fn(expr)
                    self.assertTrue(decimal.Decimal(result).is_finite())
                except CalculatorError: pass

    def test_precision(self):
        rng = random.Random(802)
        for _ in range(1000):
            x = rng.uniform(-180,180)
            for name in ('sin','cos'):
                self.assertAlmostEqual(float(evaluate(f'{name}({x})')),getattr(math,name)(math.radians(x)),places=13)
            n = rng.randrange(1,1000000)
            with decimal.localcontext() as ctx:
                ctx.prec=60
                ref=decimal.Decimal(n).sqrt()
                self.assertLessEqual(abs(decimal.Decimal(evaluate(f'sqrt({n})'))-ref),decimal.Decimal('1e-30'))

    def test_corrupt_schema_and_unicode(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'state.json'
            data={'schema':True,'settings':{},'memory':'0','history':[]}
            p.write_text(json.dumps(data)); self.assertTrue(State(p).warning)
            data['schema']=1; data['history']=[{'expression':'\ud800','result':'1','context':'DEC'}]
            p.write_text(json.dumps(data)); self.assertTrue(State(p).warning)

    def test_boundaries(self):
        for fn in (evaluate,evaluate_integer):
            for expr in ('('*65+'1'+')'*65,'-'*65+'1','1+'*512+'1',' '*4097):
                with self.assertRaises(CalculatorError): fn(expr)
        for bits in (8,16,32,64):
            lo=-(1<<(bits-1)); hi=-lo-1
            self.assertEqual(evaluate_integer(str(lo),bits),lo)
            self.assertEqual(evaluate_integer(str(hi),bits),hi)
            with self.assertRaises(CalculatorError): evaluate_integer(str(hi+1),bits)
