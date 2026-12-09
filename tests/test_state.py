import tempfile
import unittest
from pathlib import Path
from universalcalculator.state import State, LIMIT
from universalcalculator.core import CalculatorError

class StateTests(unittest.TestCase):
    def test_roundtrip(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'nested'/'state.json'; s=State(p)
            s.settings['angle']='RAD'; s.memory_action('MS','2.5'); s.record('1+1','2','DEG'); s.save()
            t=State(p); self.assertEqual(t.settings,s.settings); self.assertEqual(t.memory,'2.5'); self.assertEqual(t.history,s.history)
    def test_memory(self):
        s=State(); s.memory_action('MS','0.1'); s.memory_action('M+','0.2'); self.assertEqual(s.memory_action('MR'),'0.3'); s.memory_action('M-','0.1'); self.assertEqual(s.memory,'0.2')
        with self.assertRaises(CalculatorError): s.memory_action('MS','bad')
        self.assertEqual(s.memory,'0.2'); s.memory_action('MC'); self.assertEqual(s.memory,'0')
    def test_history_bound(self):
        s=State()
        for i in range(LIMIT+10): s.record(str(i),str(i),'DEC')
        self.assertEqual(len(s.history),LIMIT); self.assertEqual(s.history[0]['expression'],'10')
    def test_corruption(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'state.json'
            for raw in ('{','[]','{"schema":1,"settings":{"mode":true},"memory":"0","history":[]}', '{"schema":1,"settings":{},"memory":null,"history":[]}'):
                p.write_text(raw); s=State(p); self.assertTrue(s.warning); self.assertEqual(s.memory,'0'); self.assertEqual(s.settings['mode'],0)
    def test_oversized(self):
        from universalcalculator.state import MAX_BYTES
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'state.json'; p.write_bytes(b' '* (MAX_BYTES+1)); self.assertTrue(State(p).warning)
