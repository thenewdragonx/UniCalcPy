import os
import unittest
os.environ.setdefault('QT_QPA_PLATFORM','offscreen')
try:
    from PyQt6.QtWidgets import QApplication
except ModuleNotFoundError as exc:
    if exc.name != 'PyQt6': raise
    QApplication = None

@unittest.skipIf(QApplication is None, 'PyQt6 отсутствует')
class GuiTests(unittest.TestCase):
    def test_compute_and_error(self):
        from universalcalculator.gui import MainWindow
        app = QApplication.instance() or QApplication([])
        window = MainWindow()
        try:
            window.left.setText('2'); window.right.setText('3'); window.compute()
            self.assertEqual(window.result.text(),'5')
            window.operator.setCurrentText('/'); window.right.setText('0'); window.compute()
            self.assertEqual(window.result.text(),'')
            self.assertIn('Деление на ноль',window.statusBar().currentMessage())
        finally: window.close()

    def test_expression_keypad(self):
        from universalcalculator.gui import MainWindow
        app = QApplication.instance() or QApplication([])
        window = MainWindow()
        try:
            for key in ('2','+','3','*','4','='): window.key(key)
            self.assertEqual(window.result.text(),'14')
            window.key('C'); self.assertEqual(window.expression.text(),'')
            window.expression.setText('1/0'); window.compute_expression()
            self.assertEqual(window.result.text(),'')
        finally: window.close()

    def test_programmer(self):
        from universalcalculator.gui import MainWindow
        app = QApplication.instance() or QApplication([])
        window = MainWindow()
        try:
            window.mode.setCurrentIndex(1); window.bits.setCurrentText('8')
            window.base.setCurrentText('HEX'); window.expression.setText('FF')
            window.compute_expression(); self.assertEqual(window.result.text(),'FF')
            self.assertIn('DEC: -1',window.formats.text())
            window.expression.setText('1/0'); window.compute_expression()
            self.assertEqual(window.formats.text(),'')
        finally: window.close()

    def test_menu_toolbar(self):
        from universalcalculator.gui import MainWindow
        from PyQt6.QtWidgets import QToolBar
        app = QApplication.instance() or QApplication([])
        window = MainWindow()
        try:
            self.assertEqual([a.text() for a in window.menuBar().actions()],
                             ['Файл','Правка','Вид','Режим','Настройки','Справка'])
            self.assertEqual(len(window.findChild(QToolBar,'mainToolbar').actions()),5)
            window.actions['mode1'].trigger()
            self.assertEqual(window.mode.currentIndex(),1)
            window.mode.setCurrentIndex(0)
            self.assertTrue(window.actions['mode0'].isChecked())
            window.actions['angle1'].trigger()
            self.assertEqual(window.angle.currentText(),'RAD')
            window.expression.setText('2+3'); window.actions['compute'].trigger()
            self.assertEqual(window.result.text(),'5')
            window.actions['copy'].trigger()
            self.assertEqual(app.clipboard().text(),'5')
            window.actions['clear'].trigger(); window.actions['paste'].trigger()
            self.assertEqual(window.expression.text(),'5')
            self.assertFalse(window.actions['copy'].icon().isNull())
        finally: window.close()

    def test_persistent_history_and_memory(self):
        import tempfile
        from pathlib import Path
        from universalcalculator.gui import MainWindow
        app = QApplication.instance() or QApplication([])
        with tempfile.TemporaryDirectory() as d:
            path = Path(d)/'state.json'
            window = MainWindow(path)
            window.expression.setText('2+3'); window.compute_expression()
            window.memory_action('MS'); window.angle.setCurrentText('RAD'); window.close()
            window = MainWindow(path)
            try:
                self.assertEqual(window.angle.currentText(),'RAD')
                self.assertEqual(window.history_list.count(),1)
                window.memory_action('MR'); self.assertEqual(window.expression.text(),'(5)')
                window.clear_history(); self.assertEqual(window.history_list.count(),0)
            finally: window.close()

    def test_language_theme_shortcuts(self):
        from universalcalculator.gui import MainWindow
        from PyQt6.QtGui import QPalette
        app = QApplication.instance() or QApplication([])
        window = MainWindow()
        try:
            window.expression.setText('2+3')
            window.actions['en'].trigger()
            self.assertEqual(window.menuBar().actions()[0].text(),'File')
            self.assertEqual(window.mode.itemText(0),'Scientific')
            self.assertEqual(window.actions['mode0'].text(),'Scientific')
            self.assertEqual(window.expression.text(),'2+3')
            window.expression.setText('1/0'); window.compute_expression()
            self.assertEqual(window.statusBar().currentMessage(),'Division by zero')
            window.actions['dark'].trigger()
            self.assertEqual(app.palette().color(QPalette.ColorRole.Base).name(),'#202020')
            window.actions['light'].trigger()
            self.assertEqual(app.palette().color(QPalette.ColorRole.Base).name(),'#ffffff')
            window.shortcuts[0].activated.emit()
            self.assertEqual(window.expression.text(),'')
            window.actions['ru'].trigger()
            self.assertEqual(window.menuBar().actions()[0].text(),'Файл')
        finally:
            window.actions['system'].trigger(); window.close()
