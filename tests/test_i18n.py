import json
import tempfile
import unittest
from pathlib import Path
from universalcalculator.i18n import EN, translate
from universalcalculator.state import State

class PreferencesTests(unittest.TestCase):
    def test_translation(self):
        for source, target in EN.items():
            self.assertEqual(translate(source,'ru'),source)
            self.assertEqual(translate(source,'en'),target)
        self.assertEqual(translate('DEC','en'),'DEC')
        self.assertEqual(translate('Ошибка сохранения: disk','en'),'Save error: disk')

    def test_preferences_migration(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d)/'state.json'
            path.write_text(json.dumps({'schema':1,'settings':{'angle':'RAD'},'memory':'0','history':[]}))
            state = State(path)
            self.assertEqual(state.settings['language'],'ru')
            self.assertEqual(state.settings['theme'],'system')
            self.assertEqual(state.settings['angle'],'RAD')
            state.settings.update(language='en',theme='dark'); state.save()
            self.assertEqual(State(path).settings,state.settings)

    def test_invalid_preferences(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d)/'state.json'
            for settings in ({'language':'xx'},{'theme':True},{'theme':'invalid'}):
                path.write_text(json.dumps({'schema':1,'settings':settings,'memory':'0','history':[]}))
                self.assertTrue(State(path).warning)
