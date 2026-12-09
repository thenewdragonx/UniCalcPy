import json, random, unittest
from pathlib import Path
from decimal import Decimal, localcontext
from universalcalculator.core import evaluate, CalculatorError

class ExpressionTests(unittest.TestCase):
    def test_vectors(self):
        for expr, expected in json.loads(Path(__file__).with_name('expression_vectors.json').read_text()):
            with self.subTest(expr=expr): self.assertEqual(evaluate(expr), expected)
    def test_invalid(self):
        for expr in ('',' ','1+','()','(1','1)','2(3)','1 2','1e','1e12345','2**3','1//2','1_2','NaN','１','__import__("os")','[1]','1;2','1\x00'):
            with self.subTest(expr=expr), self.assertRaises(CalculatorError): evaluate(expr)
    def test_limits(self):
        for expr in (' '*4097,'('*65+'1'+')'*65,'-'*65+'1','1+'*512+'1','9'*129):
            with self.subTest(expr=expr[:20]), self.assertRaises(CalculatorError): evaluate(expr)
    def test_arithmetic_errors(self):
        for expr in ('1/(2-2)','1e999*10','1e9999'):
            with self.subTest(expr=expr), self.assertRaises(CalculatorError): evaluate(expr)
    def test_context(self):
        with localcontext() as ctx:
            ctx.prec = 2
            self.assertEqual(evaluate('0.123+0.456'),'0.579')
            self.assertEqual(ctx.prec,2)
    def test_random_integer_arithmetic(self):
        rng = random.Random(2026)
        for _ in range(1000):
            a,b,c = (rng.randint(-10000,10000) for _ in range(3))
            self.assertEqual(Decimal(evaluate(f'({a}+{b})*{c}')),a*c+b*c)
    def test_random_invalid_or_valid(self):
        rng = random.Random(2027)
        for _ in range(2000):
            expr = ''.join(rng.choices('0123+-*/().e xyz',k=rng.randrange(1,80)))
            try: self.assertTrue(Decimal(evaluate(expr)).is_finite())
            except CalculatorError: pass
