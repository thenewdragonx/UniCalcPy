"""Ограниченные инженерные операции; трансцендентные функции используют binary64."""
import math
from decimal import Decimal

CONSTANTS = {'pi': Decimal('3.141592653589793238462643383279503'), 'e': Decimal('2.718281828459045235360287471352662')}
FUNCTIONS = frozenset('sin cos tan asin acos atan sinh cosh tanh asinh acosh atanh ln log log10 exp sqrt abs'.split())

def factorial(x):
    if x < 0 or x > 449 or x != x.to_integral_value():
        raise ValueError('Факториал: требуется целое число от 0 до 449')
    return +Decimal(math.factorial(int(x)))

def power(x, y):
    if abs(y) > 10000 or (not x and y <= 0) or (x < 0 and y != y.to_integral_value()):
        raise ValueError('Недопустимая степень')
    return x ** y

def function(name, x, angle):
    if name == 'sqrt': return x.sqrt()
    if name == 'abs': return abs(x)
    if name in ("ln", "log", "log10") and x <= 0: raise ValueError("Логарифм: требуется положительное число")
    if name == 'ln': return x.ln()
    if name in ('log', 'log10'): return x.log10()
    if name == 'exp': return x.exp()
    if name not in FUNCTIONS: raise ValueError('Неизвестная функция')
    if name in ('sin','cos','tan'):
        if angle == 'DEG':
            x = x % Decimal(360)
            if name == 'tan' and abs(x) % 180 == 90: raise ValueError('Тангенс не определён')
            if x % 90 == 0:
                n = int(x / 90) % 4
                return Decimal((0,1,0,-1)[n] if name == 'sin' else (1,0,-1,0)[n] if name == 'cos' else 0)
        elif abs(x) > Decimal('1e12'): raise ValueError('Слишком большой угол')
    v = float(x)
    if not math.isfinite(v): raise ValueError('Аргумент вне диапазона')
    if angle == 'DEG' and name in ('sin','cos','tan'): v = math.radians(v)
    result = getattr(math, name)(v)
    if angle == 'DEG' and name in ('asin','acos','atan'): result = math.degrees(result)
    if not math.isfinite(result): raise ValueError('Результат вне диапазона')
    return Decimal(str(result))
