# Отчёт 0.6.0

Python 3.13.5; Python 3.14 и PyQt6 отсутствуют. Oxygen не найден, DNS invent.kde.org не разрешился. GUI не запускался. compileall выполнен успешно. GitHub Actions не использовался.

```text
test_context_isolation (test_core.CoreTests.test_context_isolation) ... ok
test_invalid (test_core.CoreTests.test_invalid) ... ok
test_operator (test_core.CoreTests.test_operator) ... ok
test_overflow (test_core.CoreTests.test_overflow) ... ok
test_vectors (test_core.CoreTests.test_vectors) ... ok
test_zero (test_core.CoreTests.test_zero) ... ok
test_arithmetic_errors (test_expression.ExpressionTests.test_arithmetic_errors) ... ok
test_context (test_expression.ExpressionTests.test_context) ... ok
test_invalid (test_expression.ExpressionTests.test_invalid) ... ok
test_limits (test_expression.ExpressionTests.test_limits) ... ok
test_random_integer_arithmetic (test_expression.ExpressionTests.test_random_integer_arithmetic) ... ok
test_random_invalid_or_valid (test_expression.ExpressionTests.test_random_invalid_or_valid) ... ok
test_vectors (test_expression.ExpressionTests.test_vectors) ... ok
test_compute_and_error (test_gui.GuiTests.test_compute_and_error) ... skipped 'PyQt6 отсутствует'
test_expression_keypad (test_gui.GuiTests.test_expression_keypad) ... skipped 'PyQt6 отсутствует'
test_menu_toolbar (test_gui.GuiTests.test_menu_toolbar) ... skipped 'PyQt6 отсутствует'
test_persistent_history_and_memory (test_gui.GuiTests.test_persistent_history_and_memory) ... skipped 'PyQt6 отсутствует'
test_programmer (test_gui.GuiTests.test_programmer) ... skipped 'PyQt6 отсутствует'
test_errors (test_programmer.ProgrammerTests.test_errors) ... ok
test_formats (test_programmer.ProgrammerTests.test_formats) ... ok
test_invalid_config (test_programmer.ProgrammerTests.test_invalid_config) ... ok
test_random (test_programmer.ProgrammerTests.test_random) ... ok
test_vectors (test_programmer.ProgrammerTests.test_vectors) ... ok
test_angle (test_science.ScienceTests.test_angle) ... ok
test_domain (test_science.ScienceTests.test_domain) ... ok
test_random (test_science.ScienceTests.test_random) ... ok
test_vectors (test_science.ScienceTests.test_vectors) ... ok
test_corruption (test_state.StateTests.test_corruption) ... ok
test_history_bound (test_state.StateTests.test_history_bound) ... ok
test_memory (test_state.StateTests.test_memory) ... ok
test_oversized (test_state.StateTests.test_oversized) ... ok
test_roundtrip (test_state.StateTests.test_roundtrip) ... ok

----------------------------------------------------------------------
Ran 32 tests in 0.277s

OK (skipped=5)

```
