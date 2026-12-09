import unittest, json, math, random
from pathlib import Path
from decimal import Decimal
from universalcalculator.core import evaluate, CalculatorError

class ScienceTests(unittest.TestCase):
    def test_vectors(self):
        for expr, angle, expected, tolerance in json.loads(Path(__file__).with_name('science_vectors.json').read_text()):
            with self.subTest(expr=expr):
                self.assertLessEqual(abs(Decimal(evaluate(expr, angle))-Decimal(expected)), Decimal(tolerance))
    def test_domain(self):
        for expr in ('sqrt(-1)','ln(0)','log(-2)','acos(2)','atanh(1)','tan(90)','(-2)^0.5','0^0','0^-1','2^10001','450!','(-1)!','2.5!','sin()','sin(1,2)','exp(1e999)','2^'*65+'1','sin('*65+'1'+')'*65):
            with self.subTest(expr=expr), self.assertRaises(CalculatorError): evaluate(expr)
    def test_random(self):
        rng=random.Random(2030)
        for _ in range(500):
            x=rng.uniform(-360,360)
            self.assertAlmostEqual(float(evaluate(f'sin({x})')),math.sin(math.radians(x)),places=13)
    def test_angle(self):
        with self.assertRaises(CalculatorError): evaluate('1','bad')
