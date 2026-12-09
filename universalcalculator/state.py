"""Ограниченное, атомарное хранение состояния без исполнения данных."""
import json
import os
import tempfile
from pathlib import Path
from .core import calculate, number, CalculatorError

DEFAULTS = {'mode': 0, 'angle': 'DEG', 'bits': '64', 'base': 'DEC', 'signed': True, 'wrap': False, 'language': 'ru', 'theme': 'system'}
LIMIT = 200
MAX_BYTES = 8 * 1024 * 1024

def validate_record(item):
    if not isinstance(item, dict) or set(item) != {'expression','result','context'}:
        raise ValueError('Запись')
    for key, limit in [('expression',4096),('result',128),('context',128)]:
        value = item[key]
        if not isinstance(value, str) or len(value) > limit:
            raise ValueError('Запись')
        value.encode('utf-8')

class State:
    def __init__(self, path=None):
        self.path = Path(path) if path is not None else None
        self.settings = DEFAULTS.copy()
        self.history = []
        self.memory = '0'
        self.warning = ''
        if self.path is not None:
            self.load()

    def load(self):
        try:
            with self.path.open('rb') as f:
                raw = f.read(MAX_BYTES + 1)
            if len(raw) > MAX_BYTES: raise ValueError('Размер файла')
            data = json.loads(raw)
            if not isinstance(data, dict) or type(data.get('schema')) is not int or data.get('schema') != 1: raise ValueError('Версия формата')
            settings = data['settings']
            if not isinstance(settings, dict): raise ValueError('Настройки')
            choices = {'mode': (0,1), 'angle': ('DEG','RAD'), 'bits': ('8','16','32','64'), 'base': ('DEC','HEX','OCT','BIN'), 'signed': (True,False), 'wrap': (True,False), 'language': ('ru','en'), 'theme': ('system','light','dark')}
            clean = DEFAULTS.copy()
            for k, allowed in choices.items():
                v = settings.get(k, DEFAULTS[k])
                if type(v) is not type(DEFAULTS[k]) or v not in allowed: raise ValueError(k)
                clean[k] = v
            memory = data['memory']
            if not isinstance(memory, str): raise ValueError('Память')
            number(memory)
            history = data['history']
            if not isinstance(history,list) or len(history)>LIMIT: raise ValueError('История')
            for item in history: validate_record(item)
            self.settings, self.memory, self.history = clean, memory, history
        except FileNotFoundError: pass
        except (OSError, ValueError, TypeError, KeyError, RecursionError, AttributeError):
            self.warning = 'Не удалось прочитать настройки; используются значения по умолчанию.'

    def save(self):
        if self.path is None: return
        self.path.parent.mkdir(parents=True, exist_ok=True)
        tmp = None
        try:
            with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', dir=self.path.parent, delete=False) as f:
                tmp = f.name
                json.dump({'schema':1,'settings':self.settings,'memory':self.memory,'history':self.history}, f, ensure_ascii=False)
                f.flush(); os.fsync(f.fileno())
            os.replace(tmp,self.path)
        finally:
            if tmp is not None and os.path.exists(tmp): os.unlink(tmp)

    def record(self, expression, result, context):
        item = {'expression':expression,'result':result,'context':context}
        try: validate_record(item)
        except ValueError as exc: raise CalculatorError('Некорректная запись истории') from exc
        self.history.append(item)
        del self.history[:-LIMIT]

    def memory_action(self, action, value=''):
        if action == 'MC': self.memory = '0'
        elif action == 'MR': return self.memory
        elif action == 'MS': self.memory = calculate(value,'+','0')
        elif action in ('M+','M-'): self.memory = calculate(self.memory,action[1],value)
        else: raise CalculatorError('Неизвестная операция памяти')
        return self.memory
