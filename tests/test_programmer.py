import json, random, unittest
from pathlib import Path
from universalcalculator.programmer import evaluate_integer as e, representations
from universalcalculator.core import CalculatorError
class ProgrammerTests(unittest.TestCase):
    def test_vectors(self):
        for *args, expected in json.loads(Path(__file__).with_name('programmer_vectors.json').read_text()):
            with self.subTest(args=args): self.assertEqual(e(*args),expected)
    def test_errors(self):
        for s in ('128','127+1','-129','-128/-1','1/0','1<<8','1>>-1','1.2','__import__(1)','1 2','(', '('*65+'1'+')'*65,'1+'*600+'1','9'*4097):
            with self.subTest(s=s), self.assertRaises(CalculatorError): e(s,8)
    def test_formats(self):
        self.assertEqual(representations(-1,8),{'BIN':'11111111','OCT':'377','DEC':'-1','HEX':'FF'})
        for bits in (8,16,32,64):
            for signed in (True,False):
                n=-1 if signed else (1<<bits)-1
                for k,base in [('BIN',2),('OCT',8),('HEX',16),('DEC',10)]:
                    self.assertEqual(e(representations(n,bits)[k],bits,signed,base),n)
    def test_random(self):
        rng=random.Random(44)
        for bits in (8,16,32,64):
            mask=(1<<bits)-1
            for _ in range(250):
                a,b=rng.randrange(mask+1),rng.randrange(mask+1)
                for op,expected in [('+',(a+b)&mask),('-', (a-b)&mask),('*',(a*b)&mask),('&',a&b),('|',a|b),('^',a^b)]:
                    self.assertEqual(e(f'{a}{op}{b}',bits,False,10,True),expected)
    def test_invalid_config(self):
        for bits,base in [(7,10),(8,3)]:
            with self.assertRaises(CalculatorError): e('1',bits,True,base)
