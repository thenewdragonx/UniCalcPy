"""Графический интерфейс, не содержащий математических алгоритмов."""
import sys
from pathlib import Path
from PyQt6.QtCore import QStandardPaths
from PyQt6.QtWidgets import QListWidget
from universalcalculator.state import State
from universalcalculator.i18n import translate
from PyQt6.QtGui import QAction, QActionGroup, QIcon, QKeySequence, QShortcut, QPalette, QColor
from PyQt6.QtWidgets import QMessageBox, QStyle, QToolBar
from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QGridLayout, QLineEdit, QComboBox, QPushButton, QLabel, QCheckBox
from universalcalculator.core import calculate, evaluate, CalculatorError
from universalcalculator import __version__
from universalcalculator.programmer import evaluate_integer, representations

class MainWindow(QMainWindow):
    def __init__(self, state_path=None):
        super().__init__()
        self.state = State(state_path)
        self.language = self.state.settings['language']
        self.theme = self.state.settings['theme']
        self._translations = []
        app = QApplication.instance()
        if not hasattr(app, "_calculator_system_palette"):
            app._calculator_system_palette = QPalette(app.palette())
        self._system_palette = QPalette(app._calculator_system_palette)
        self.setWindowTitle(f'UniversalCalculator {__version__}')
        self.resize(520, 420)
        panel = QWidget(self)
        layout = QVBoxLayout(panel)
        self.expression = QLineEdit(); self.expression.setMaxLength(4096)
        self.localize(self.expression.setPlaceholderText, 'Например: (2+3)*4')
        self.expression.returnPressed.connect(self.compute_expression)
        self.mode = QComboBox(); self.mode.addItems(['Инженерный', 'Программист'])
        for i, label in enumerate(('Инженерный','Программист')):
            self.localize(lambda text, i=i: self.mode.setItemText(i,text), label)
        layout.addWidget(self.mode)
        layout.addWidget(self.expression)
        self.program_panel = QWidget(); pl = QVBoxLayout(self.program_panel)
        options = QHBoxLayout()
        self.bits = QComboBox(); self.bits.addItems(['8','16','32','64']); self.bits.setCurrentText('64')
        self.base = QComboBox(); self.base.addItems(['DEC','HEX','OCT','BIN'])
        self.signed = QCheckBox('Знаковый'); self.signed.setChecked(True)
        self.wrap = QCheckBox('Циклическое переполнение')
        self.localize(self.signed.setText, 'Знаковый'); self.localize(self.wrap.setText, 'Циклическое переполнение')
        for w in (self.bits,self.base,self.signed,self.wrap): options.addWidget(w)
        pl.addLayout(options)
        keys = QGridLayout()
        for i,k in enumerate(('A','B','C','D','E','F','&','|','^','~','<<','>>','%')):
            b = QPushButton(k); b.clicked.connect(lambda checked=False,k=k: self.expression.insert(k)); keys.addWidget(b,i//6,i%6)
        pl.addLayout(keys)
        self.formats = QLineEdit(); self.formats.setReadOnly(True); pl.addWidget(self.formats)
        layout.addWidget(self.program_panel); self.program_panel.hide()
        self.mode.currentIndexChanged.connect(self.switch_mode)
        keypad = QGridLayout()
        for i, key in enumerate(('7','8','9','/','(', '4','5','6','*',')', '1','2','3','-','⌫', '0','.','+','=','C')):
            button = QPushButton(key)
            button.clicked.connect(lambda checked=False, k=key: self.key(k))
            keypad.addWidget(button, i//5, i%5)
        layout.addLayout(keypad)
        self.angle = QComboBox(); self.angle.addItems(['DEG', 'RAD'])
        layout.addWidget(self.angle)
        scientific = QGridLayout()
        for i, key in enumerate(('sin(', 'cos(', 'tan(', 'asin(', 'acos(', 'atan(', 'sinh(', 'cosh(', 'tanh(', 'ln(', 'log(', 'exp(', 'sqrt(', 'abs(', 'pi', 'e', '^', '!')):
            button = QPushButton(key)
            button.clicked.connect(lambda checked=False, k=key: self.key(k))
            scientific.addWidget(button, i//6, i%6)
        layout.addLayout(scientific)
        label = QLabel(); self.localize(label.setText, 'Операция с двумя числами'); layout.addWidget(label)
        row = QHBoxLayout()
        self.left = QLineEdit('0'); self.left.setMaxLength(128)
        self.right = QLineEdit('0'); self.right.setMaxLength(128)
        self.operator = QComboBox(); self.operator.addItems(['+', '-', '*', '/'])
        for widget in (self.left, self.operator, self.right): row.addWidget(widget)
        layout.addLayout(row)
        button = QPushButton(); self.localize(button.setText, 'Вычислить'); button.clicked.connect(self.compute)
        layout.addWidget(button)
        self.result = QLineEdit(); self.result.setReadOnly(True)
        label = QLabel(); self.localize(label.setText, 'Результат'); layout.addWidget(label); layout.addWidget(self.result)
        self.left.returnPressed.connect(self.compute); self.right.returnPressed.connect(self.compute)
        self.setCentralWidget(panel)
        self.status('Готово')
        self.setup_actions()
        memory_row = QHBoxLayout()
        for name in ('MC','MR','MS','M+','M-'):
            b = QPushButton(name); b.clicked.connect(lambda checked=False, n=name: self.memory_action(n)); memory_row.addWidget(b)
        layout.addLayout(memory_row)
        self.history_list = QListWidget(); layout.addWidget(self.history_list)
        clear_history = QPushButton(); self.localize(clear_history.setText, 'Очистить историю'); clear_history.clicked.connect(self.clear_history); layout.addWidget(clear_history)
        self.refresh_history()
        for name in ('mode','angle','bits','base','signed','wrap'):
            widget = getattr(self,name); value = self.state.settings[name]
            if name == 'mode': widget.setCurrentIndex(value)
            elif name in ('signed','wrap'): widget.setChecked(value)
            else: widget.setCurrentText(value)
        self.apply_theme()
        self.setup_shortcuts()
        if self.state.warning: self.status(self.state.warning)

    def tr_text(self, message):
        return translate(message, self.language)

    def localize(self, setter, source):
        self._translations.append((setter, source))
        setter(self.tr_text(source))

    def status(self, source):
        self._status_source = source
        self.statusBar().showMessage(self.tr_text(source))

    def set_language(self, language):
        self.language = language
        self.actions[language].setChecked(True)
        for setter, source in self._translations:
            setter(self.tr_text(source))
        self.status(self._status_source)
        self.persist()

    def set_theme(self, theme):
        self.theme = theme
        self.actions[theme].setChecked(True)
        self.apply_theme()
        self.persist()

    def apply_theme(self):
        palette = QPalette(self._system_palette)
        if self.theme != 'system':
            dark = self.theme == 'dark'
            colors = {'Window': '#303030' if dark else '#f0f0f0',
                      'WindowText': '#ffffff' if dark else '#202020',
                      'Base': '#202020' if dark else '#ffffff',
                      'AlternateBase': '#383838' if dark else '#e8e8e8',
                      'Text': '#ffffff' if dark else '#202020',
                      'Button': '#404040' if dark else '#e5e5e5',
                      'ButtonText': '#ffffff' if dark else '#202020',
                      'Highlight': '#2864a0', 'HighlightedText': '#ffffff',
                      'ToolTipBase': '#303030' if dark else '#ffffff',
                      'ToolTipText': '#ffffff' if dark else '#202020'}
            for role, color in colors.items():
                palette.setColor(getattr(QPalette.ColorRole, role), QColor(color))
            for role in ('WindowText','Text','ButtonText'):
                palette.setColor(QPalette.ColorGroup.Disabled, getattr(QPalette.ColorRole,role), QColor('#888888'))
        QApplication.instance().setPalette(palette)

    def setup_shortcuts(self):
        self.shortcuts = []
        for key, callback in [('Escape', lambda: self.key('C')), ('Ctrl+Return', self.compute_expression),
                              ('Ctrl+1', lambda: self.mode.setCurrentIndex(0)), ('Ctrl+2', lambda: self.mode.setCurrentIndex(1)),
                              ('Ctrl+L', self.expression.setFocus)]:
            shortcut = QShortcut(QKeySequence(key), self)
            shortcut.activated.connect(callback)
            self.shortcuts.append(shortcut)

    def refresh_history(self):
        self.history_list.clear()
        for item in reversed(self.state.history):
            self.history_list.addItem(f"{item['expression']} = {item['result']} [{item['context']}]")

    def clear_history(self):
        self.state.history.clear(); self.refresh_history(); self.persist()

    def persist(self):
        self.state.settings.update(language=self.language, theme=self.theme, mode=self.mode.currentIndex(), angle=self.angle.currentText(), bits=self.bits.currentText(), base=self.base.currentText(), signed=self.signed.isChecked(), wrap=self.wrap.isChecked())
        try: self.state.save()
        except OSError as exc: self.status(f'Ошибка сохранения: {exc}')

    def closeEvent(self, event):
        self.persist(); super().closeEvent(event)

    def memory_action(self, name):
        try:
            if name != 'MC' and self.mode.currentIndex() == 1:
                raise CalculatorError('Память доступна в инженерном режиме')
            value = self.state.memory_action(name, self.result.text())
            if name == 'MR': self.expression.insert(f'({value})')
            self.persist()
        except CalculatorError as exc: self.status(str(exc))

    def record(self, expression, context):
        self.state.record(expression, self.result.text(), context)
        self.refresh_history(); self.persist()

    def setup_actions(self):
        self.actions = {}
        def action(name, label, callback, icon, fallback, shortcut=None):
            a = QAction(QIcon(str(Path(__file__).with_name("icons") / (name + ".svg"))), label, self)
            self.localize(a.setText, label)
            a.setObjectName(name)
            if shortcut is not None: a.setShortcut(shortcut)
            a.triggered.connect(callback)
            self.actions[name] = a
            return a
        sp = QStyle.StandardPixmap
        sk = QKeySequence.StandardKey
        clear = action('clear', 'Очистить', lambda: self.key('C'), 'edit-clear', sp.SP_DialogResetButton)
        quit_action = action('quit', 'Выход', self.close, 'application-exit', sp.SP_DialogCloseButton, sk.Quit)
        copy = action('copy', 'Копировать', self.copy_value, 'edit-copy', sp.SP_FileIcon)
        paste = action('paste', 'Вставить', self.expression.paste, 'edit-paste', sp.SP_DialogOpenButton)
        compute = action('compute', 'Вычислить', self.compute_expression, 'accessories-calculator', sp.SP_DialogApplyButton)
        about = action('about', 'О программе', self.show_about, 'help-about', sp.SP_MessageBoxInformation)
        toolbar = QToolBar('Основная панель', self); toolbar.setObjectName('mainToolbar')
        self.addToolBar(toolbar)
        self.localize(toolbar.setWindowTitle, 'Основная панель')
        for a in (clear, copy, paste, compute, about): toolbar.addAction(a)
        modes_toolbar = QToolBar('Режимы', self); modes_toolbar.setObjectName('modeToolbar')
        self.addToolBar(modes_toolbar)
        self.localize(modes_toolbar.setWindowTitle, 'Режимы')
        menu = self.menuBar()
        def add_menu(parent, source):
            item = parent.addMenu(source); self.localize(item.setTitle, source); return item
        file_menu = add_menu(menu, 'Файл'); file_menu.addAction(clear); file_menu.addAction(quit_action)
        edit = add_menu(menu, 'Правка'); edit.addAction(copy); edit.addAction(paste)
        view = add_menu(menu, 'Вид'); view.addAction(toolbar.toggleViewAction())
        mode = add_menu(menu, 'Режим'); settings = add_menu(menu, 'Настройки')
        self.bind_choices(mode, self.mode, 'mode')
        self.bind_choices(settings, self.angle, 'angle')
        for name in ('mode0','mode1','angle0','angle1'): modes_toolbar.addAction(self.actions[name])
        view.addAction(modes_toolbar.toggleViewAction())
        add_menu(menu, 'Справка').addAction(about)
        for source, options, current, callback in (
            ('Язык', [('ru','Русский'),('en','English')], self.language, self.set_language),
            ('Тема', [('system','Системная'),('light','Светлая'),('dark','Тёмная')], self.theme, self.set_theme)):
            submenu = add_menu(settings, source)
            group = QActionGroup(self); group.setExclusive(True)
            for value, label in options:
                a = QAction(group); a.setCheckable(True); a.setChecked(value == current)
                self.localize(a.setText, label)
                a.triggered.connect(lambda checked=False, v=value, cb=callback: cb(v))
                submenu.addAction(a); self.actions[value] = a

    def bind_choices(self, menu, combo, prefix):
        group = QActionGroup(self); group.setExclusive(True)
        choices = []
        for index in range(combo.count()):
            a = QAction(QIcon(str(Path(__file__).with_name("icons") / f"{prefix}{index}.svg")), combo.itemText(index), group); a.setCheckable(True)
            if prefix == 'mode': self.localize(a.setText, ('Инженерный','Программист')[index])
            a.setChecked(index == combo.currentIndex())
            a.triggered.connect(lambda checked=False, i=index: combo.setCurrentIndex(i))
            menu.addAction(a); choices.append(a); self.actions[f'{prefix}{index}'] = a
        combo.currentIndexChanged.connect(lambda i: choices[i].setChecked(True) if 0 <= i < len(choices) else None)

    def copy_value(self):
        focused = self.focusWidget()
        if isinstance(focused, QLineEdit) and focused.hasSelectedText():
            focused.copy()
        else:
            QApplication.clipboard().setText(self.result.text() or self.expression.text())

    def show_about(self):
        QMessageBox.about(self, self.tr_text('О программе'), f'UniversalCalculator {__version__}\nPython / PyQt6')

    def switch_mode(self, index):
        self.program_panel.setVisible(index == 1)
        self.expression.clear(); self.result.clear(); self.formats.clear()
    def key(self, key):
        if key == '=': self.compute_expression()
        elif key == 'C': self.expression.clear(); self.result.clear(); self.formats.clear()
        elif key == '⌫': self.expression.backspace()
        else: self.expression.insert(key)
        self.expression.setFocus()
    def compute_expression(self):
        try:
            self.formats.clear()
            if self.mode.currentIndex() == 1:
                bits = int(self.bits.currentText())
                value = evaluate_integer(self.expression.text(), bits, self.signed.isChecked(), {'DEC':10,'HEX':16,'OCT':8,'BIN':2}[self.base.currentText()], self.wrap.isChecked())
                formats = representations(value,bits)
                self.result.setText(formats[self.base.currentText()])
                self.formats.setText('  '.join(f'{k}: {v}' for k,v in formats.items()))
            else:
                self.result.setText(evaluate(self.expression.text(), self.angle.currentText()))
            self.status('Готово')
            self.record(self.expression.text(), self.angle.currentText() if self.mode.currentIndex()==0 else f'{self.base.currentText()} {self.bits.currentText()} signed={self.signed.isChecked()} wrap={self.wrap.isChecked()}')
        except CalculatorError as exc:
            self.result.clear(); self.status(str(exc))
    def compute(self):
        try:
            self.result.setText(calculate(self.left.text(), self.operator.currentText(), self.right.text()))
            self.status('Готово')
            self.record(f'{self.left.text()}{self.operator.currentText()}{self.right.text()}', 'DEC')
        except CalculatorError as exc:
            self.result.clear(); self.status(str(exc))

def main():
    app = QApplication(sys.argv)
    app.setOrganizationName('UniversalCalculator'); app.setApplicationName('UniversalCalculator')
    path = Path(QStandardPaths.writableLocation(QStandardPaths.StandardLocation.AppConfigLocation)) / 'state.json'
    window = MainWindow(path); window.show()
    return app.exec()
