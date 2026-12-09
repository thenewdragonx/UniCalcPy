"""Стабильные ключи перевода: исходные русские сообщения не меняют API ядра."""
EN = {
    'Например: (2+3)*4': 'Example: (2+3)*4', 'Инженерный': 'Scientific',
    'Программист': 'Programmer', 'Знаковый': 'Signed', 'Циклическое переполнение': 'Wrap on overflow',
    'Операция с двумя числами': 'Two-number operation', 'Вычислить': 'Calculate', 'Результат': 'Result',
    'Готово': 'Ready', 'Очистить историю': 'Clear history', 'Очистить': 'Clear', 'Выход': 'Exit',
    'Копировать': 'Copy', 'Вставить': 'Paste', 'О программе': 'About', 'Основная панель': 'Main toolbar',
    'Режимы': 'Modes', 'Файл': 'File', 'Правка': 'Edit', 'Вид': 'View', 'Режим': 'Mode',
    'Настройки': 'Settings', 'Справка': 'Help', 'Язык': 'Language', 'Тема': 'Theme',
    'Системная': 'System', 'Светлая': 'Light', 'Тёмная': 'Dark',
    'Память доступна в инженерном режиме': 'Memory is available in scientific mode',
    'Ошибка сохранения': 'Save error', 'Не удалось прочитать настройки; используются значения по умолчанию.': 'Could not read settings; defaults are used.',
    'Некорректное число': 'Invalid number', 'Число вне диапазона': 'Number out of range',
    'Деление на ноль': 'Division by zero', 'Неизвестная операция': 'Unknown operation',
    'Результат вне диапазона или области определения': 'Result out of range or domain',
    'Неизвестная единица угла': 'Unknown angle unit', 'Слишком длинное выражение': 'Expression too long',
    'Недопустимый символ': 'Invalid character', 'Слишком много токенов': 'Too many tokens',
    'Слишком глубокое выражение': 'Expression nested too deeply', 'Ожидалась скобка функции': 'Expected function parenthesis',
    'Ожидалась закрывающая скобка': 'Expected closing parenthesis', 'Результат не является конечным числом': 'Non-finite result',
    'Лишний токен': 'Unexpected token', 'Недопустимый формат': 'Invalid format', 'Переполнение': 'Overflow',
    'Некорректное целое число': 'Invalid integer', 'Ожидалась скобка': 'Expected parenthesis',
    'Недопустимый сдвиг': 'Invalid shift', 'Недопустимая разрядность': 'Invalid word size',
    'Неизвестная операция памяти': 'Unknown memory operation',
}

def translate(message, language):
    if language != 'en': return message
    if message.startswith('Ошибка сохранения: '):
        return EN['Ошибка сохранения'] + ': ' + message.split(': ', 1)[1]
    return EN.get(message, message)
