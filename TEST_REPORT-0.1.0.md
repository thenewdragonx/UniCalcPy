# Отчёт о тестировании 0.1.0

Среда: Python 3.13.5, PyQt6 и Python 3.14 отсутствуют. GUI не запускался. Синтаксическая компиляция compileall выполнена.

```text
test_context_isolation (test_core.CoreTests.test_context_isolation) ... ok
test_invalid (test_core.CoreTests.test_invalid) ... ok
test_operator (test_core.CoreTests.test_operator) ... ok
test_overflow (test_core.CoreTests.test_overflow) ... ok
test_vectors (test_core.CoreTests.test_vectors) ... ok
test_zero (test_core.CoreTests.test_zero) ... ok
test_compute_and_error (test_gui.GuiTests.test_compute_and_error) ... skipped 'PyQt6 отсутствует'

----------------------------------------------------------------------
Ran 7 tests in 0.003s

OK (skipped=1)
```
