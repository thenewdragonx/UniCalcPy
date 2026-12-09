"""Целочисленный режим с фиксированной разрядностью и безопасным парсером."""
import re
from .core import CalculatorError

_TOKEN = re.compile(r'<<|>>|[()+*/%&|^~\-]|[0-9A-Za-z]+')
_WORDS = {'AND':'&','OR':'|','XOR':'^','NOT':'~'}
_LITERAL = re.compile(r'[0-9A-F]+')
_PRECEDENCE = {'|':1,'^':2,'&':3,'<<':4,'>>':4,'+':5,'-':5,'*':6,'/':6,'%':6}

def evaluate_integer(expression: str, bits: int = 64, signed: bool = True, base: int = 10, wrap: bool = False) -> int:
    """Арифметика проверяет переполнение; wrap включает циклическую арифметику."""
    if bits not in (8,16,32,64) or base not in (2,8,10,16):
        raise CalculatorError('Недопустимый формат')
    if len(expression)>4096: raise CalculatorError('Слишком длинное выражение')
    mask=(1<<bits)-1
    lo=-(1<<(bits-1)) if signed else 0
    hi=(1<<(bits-1))-1 if signed else mask
    def decode(n):
        n &= mask
        return n-(1<<bits) if signed and n>hi else n
    def checked(n):
        if wrap: return decode(n)
        if not lo<=n<=hi: raise CalculatorError('Переполнение')
        return n
    tokens=[]; pos=0
    while pos<len(expression):
        if expression[pos] in ' \t\r\n': pos+=1; continue
        m=_TOKEN.match(expression,pos)
        if not m: raise CalculatorError('Недопустимый символ')
        t=m.group().upper(); tokens.append(_WORDS.get(t,t)); pos=m.end()
        if len(tokens)>1024: raise CalculatorError('Слишком много токенов')
    i=0
    def peek(): return tokens[i] if i<len(tokens) else ''
    def take():
        nonlocal i
        t=peek(); i+=1; return t
    def literal(t, negative=False):
        radix=base
        if t[:2] in ('0X','0B','0O') and not (base==16 and t[:2]=='0B'):
            radix={'0X':16,'0B':2,'0O':8}[t[:2]]; t=t[2:]
        if not t or len(t)>64 or not _LITERAL.fullmatch(t): raise CalculatorError('Некорректное целое число')
        try: n=int(t,radix)
        except ValueError as exc: raise CalculatorError('Некорректное целое число') from exc
        if negative: return checked(-n)
        if radix!=10:
            if n>mask and not wrap: raise CalculatorError('Переполнение')
            return decode(n)
        return checked(n)
    def parse(minimum=1, depth=0):
        if depth>64: raise CalculatorError('Слишком глубокое выражение')
        t=take()
        if t=='(':
            a=parse(1,depth+1)
            if take()!=')': raise CalculatorError('Ожидалась скобка')
        elif t in ('+','-','~'):
            if t=='-' and _LITERAL.fullmatch(peek()) and base==10:
                if depth >= 64: raise CalculatorError("Слишком глубокое выражение")
                a=literal(take(),True)
            else:
                a=parse(7,depth+1)
                a=decode(~a) if t=='~' else checked(-a) if t=='-' else a
        else: a=literal(t)
        while peek() in _PRECEDENCE and _PRECEDENCE[peek()]>=minimum:
            op=take(); b=parse(_PRECEDENCE[op]+1,depth+1)
            if op=='+': a=checked(a+b)
            elif op=='-': a=checked(a-b)
            elif op=='*': a=checked(a*b)
            elif op in ('/','%'):
                if b==0: raise CalculatorError('Деление на ноль')
                q=abs(a)//abs(b)*(-1 if (a<0)!=(b<0) else 1)
                a=checked(q if op=='/' else a-q*b)
            elif op in ('<<','>>'):
                if not 0<=b<bits: raise CalculatorError('Недопустимый сдвиг')
                a=decode(a<<b) if op=='<<' else decode(a>>b)
            elif op=='&': a=decode(a&b)
            elif op=='|': a=decode(a|b)
            else: a=decode(a^b)
        return a
    result=parse()
    if i!=len(tokens): raise CalculatorError('Лишний токен')
    return result

def representations(value: int, bits: int) -> dict[str,str]:
    if bits not in (8,16,32,64): raise CalculatorError('Недопустимая разрядность')
    n=value & ((1<<bits)-1)
    return {'BIN':format(n,f'0{bits}b'),'OCT':format(n,f'0{(bits+2)//3}o'),'DEC':str(value),'HEX':format(n,f'0{bits//4}X')}
