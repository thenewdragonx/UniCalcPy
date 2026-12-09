"""Независимое математическое ядро: операции над двумя числами."""
from decimal import Decimal, DecimalException, localcontext, Context, ROUND_HALF_EVEN
import re
from .science import CONSTANTS, FUNCTIONS, function, factorial, power

class CalculatorError(ValueError):
    pass

_NUMBER = re.compile(r'[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][+-]?[0-9]{1,4})?')
_CONTEXT = Context(prec=34, Emin=-999, Emax=999, rounding=ROUND_HALF_EVEN)

def number(text: str) -> Decimal:
    if len(text) > 128 or not _NUMBER.fullmatch(text):
        raise CalculatorError('Некорректное число')
    try:
        with localcontext(_CONTEXT) as ctx:
            value = ctx.create_decimal(text)
            if not value.is_finite():
                raise CalculatorError('Некорректное число')
            return value
    except DecimalException as exc:
        raise CalculatorError('Число вне диапазона') from exc

def calculate(left: str, op: str, right: str) -> str:
    a, b = number(left), number(right)
    try:
        with localcontext(_CONTEXT):
            match op:
                case '+': result = a + b
                case '-': result = a - b
                case '*': result = a * b
                case '/':
                    if not b: raise CalculatorError('Деление на ноль')
                    result = a / b
                case _: raise CalculatorError('Неизвестная операция')
            return str(result.normalize()) if result else '0'
    except CalculatorError:
        raise
    except (DecimalException, ValueError, OverflowError) as exc:
        raise CalculatorError('Результат вне диапазона или области определения') from exc

# Ограничения защищают от чрезмерной глубины и объёма вычислений.
_TOKEN = re.compile(r'(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][+-]?[0-9]{1,4})?|[a-z][a-z0-9]*|[()+*/^!-]')

def evaluate(expression: str, angle: str = 'DEG') -> str:
    """Вычисляет выражение методом рекурсивного спуска, без исполнения кода."""
    if angle not in ('DEG', 'RAD'):
        raise CalculatorError('Неизвестная единица угла')
    if len(expression) > 4096:
        raise CalculatorError('Слишком длинное выражение')
    tokens = []
    pos = 0
    while pos < len(expression):
        if expression[pos] in ' \t\r\n':
            pos += 1
            continue
        match = _TOKEN.match(expression, pos)
        if not match:
            raise CalculatorError('Недопустимый символ')
        tokens.append(match.group())
        pos = match.end()
        if len(tokens) > 1024:
            raise CalculatorError('Слишком много токенов')
    index = 0
    def peek():
        return tokens[index] if index < len(tokens) else ''
    def take():
        nonlocal index
        token = peek()
        index += 1
        return token
    def unary(depth):
        if depth > 64:
            raise CalculatorError('Слишком глубокое выражение')
        token = take()
        if token in ('+', '-'):
            value = unary(depth + 1)
            return -value if token == '-' else value
        index_back()
        return exponent(depth)
    def index_back():
        nonlocal index
        index -= 1
    def atom(depth):
        token = take()
        if token in CONSTANTS:
            return +CONSTANTS[token]
        if token in FUNCTIONS:
            if take() != '(': raise CalculatorError('Ожидалась скобка функции')
            value = expr(depth + 1)
            if take() != ')': raise CalculatorError('Ожидалась закрывающая скобка')
            return function(token, value, angle)
        if token == '(':
            value = expr(depth + 1)
            if take() != ')':
                raise CalculatorError('Ожидалась закрывающая скобка')
            return value
        return number(token)
    def exponent(depth):
        value = atom(depth)
        while peek() == '!':
            take()
            value = factorial(value)
        if peek() == '^':
            take()
            value = power(value, unary(depth + 1))
        return value
    def term(depth):
        value = unary(depth)
        while peek() in ('*', '/'):
            op = take()
            rhs = unary(depth)
            if op == '/' and not rhs:
                raise CalculatorError('Деление на ноль')
            value = value * rhs if op == '*' else value / rhs
        return value
    def expr(depth):
        value = term(depth)
        while peek() in ('+', '-'):
            op = take()
            rhs = term(depth)
            value = value + rhs if op == '+' else value - rhs
        return value
    try:
        with localcontext(_CONTEXT):
            result = expr(0)
            if not result.is_finite(): raise CalculatorError("Результат не является конечным числом")
            if index != len(tokens):
                raise CalculatorError('Лишний токен')
            return str(result.normalize()) if result else '0'
    except CalculatorError:
        raise
    except (DecimalException, ValueError, OverflowError) as exc:
        raise CalculatorError('Результат вне диапазона или области определения') from exc
