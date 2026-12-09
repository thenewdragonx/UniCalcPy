import unittest
import tempfile
from pathlib import Path
from unittest.mock import patch
from universalcalculator.state import State
from universalcalculator.core import CalculatorError, evaluate
from universalcalculator.programmer import evaluate_integer

class ReleaseTests(unittest.TestCase):
    def test_invalid_history(self):
        s=State()
        for args in [(None,'1','DEC'), ('x'*4097,'1','DEC'), ('1','\ud800','DEC'), ('1','1','x'*129)]:
            with self.assertRaises(CalculatorError): s.record(*args)
        self.assertEqual(s.history, [])
    def test_atomic_failure(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'state.json'; s=State(p); s.save(); before=p.read_bytes()
            s.memory_action('MS','42')
            with patch('universalcalculator.state.os.replace',side_effect=OSError('failure')):
                with self.assertRaises(OSError): s.save()
            self.assertEqual(p.read_bytes(),before)
            self.assertEqual(list(Path(d).iterdir()),[p])
    def test_injection(self):
        for fn in (evaluate,evaluate_integer):
            for expr in ("__import__('os')",'1;2','[1]','1\x00+2','1\n#comment'):
                with self.assertRaises(CalculatorError): fn(expr)
    def test_unsigned_boundaries(self):
        for bits in (8,16,32,64):
            hi=(1<<bits)-1
            self.assertEqual(evaluate_integer(str(hi),bits,False),hi)
            with self.assertRaises(CalculatorError): evaluate_integer(f'{hi}+1',bits,False)
            self.assertEqual(evaluate_integer(f'{hi}+1',bits,False,wrap=True),0)
