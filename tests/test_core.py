import json
from pathlib import Path
import unittest
from decimal import localcontext
from universalcalculator.core import calculate, CalculatorError

class CoreTests(unittest.TestCase):
    def test_vectors(self):
        for a, op, b, expected in json.loads(Path(__file__).with_name('vectors.json').read_text()):
            with self.subTest(a=a, op=op, b=b): self.assertEqual(calculate(a, op, b), expected)
    def test_invalid(self):
        for value in ('NaN','Infinity','1_000','1+2','', '1e9999','9'*129,'__import__("os")','１'):
            with self.subTest(value=value), self.assertRaises(CalculatorError): calculate(value,'+','1')
    def test_zero(self):
        for value in ('0','-0','0.000'):
            with self.subTest(value=value), self.assertRaises(CalculatorError): calculate('1','/',value)
    def test_operator(self):
        with self.assertRaises(CalculatorError): calculate('1','**','2')
    def test_overflow(self):
        with self.assertRaises(CalculatorError): calculate('1e999','*','10')
    def test_context_isolation(self):
        with localcontext() as ctx:
            ctx.prec = 2
            self.assertEqual(calculate('0.123','+','0.456'),'0.579')
            self.assertEqual(ctx.prec,2)
