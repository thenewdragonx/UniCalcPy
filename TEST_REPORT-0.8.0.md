# Отчёт 0.8.0

Python 3.13.5; PyQt6, Python 3.14 и Oxygen отсутствуют. DNS KDE не разрешился. GUI не проверен. GitHub Actions не использовался.

## Автотесты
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
test_language_theme_shortcuts (test_gui.GuiTests.test_language_theme_shortcuts) ... skipped 'PyQt6 отсутствует'
test_menu_toolbar (test_gui.GuiTests.test_menu_toolbar) ... skipped 'PyQt6 отсутствует'
test_persistent_history_and_memory (test_gui.GuiTests.test_persistent_history_and_memory) ... skipped 'PyQt6 отсутствует'
test_programmer (test_gui.GuiTests.test_programmer) ... skipped 'PyQt6 отсутствует'
test_invalid_preferences (test_i18n.PreferencesTests.test_invalid_preferences) ... ok
test_preferences_migration (test_i18n.PreferencesTests.test_preferences_migration) ... ok
test_translation (test_i18n.PreferencesTests.test_translation) ... ok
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
test_boundaries (test_stress.StressTests.test_boundaries) ... ok
test_corrupt_schema_and_unicode (test_stress.StressTests.test_corrupt_schema_and_unicode) ... ok
test_fuzz (test_stress.StressTests.test_fuzz) ... ok
test_precision (test_stress.StressTests.test_precision) ... ok
test_threads (test_stress.StressTests.test_threads) ... ok

----------------------------------------------------------------------
Ran 41 tests in 0.374s

OK (skipped=6)
```

compileall: успешно. 20 000 вызовов фаззинга, 8 000 проверок в потоках, 3 000 проверок точности. Первоначальный тест глубины выявил обход на отрицательном литерале; исправлен.

## Benchmark
20 000 вызовов каждого сценария; затем 2 000 под tracemalloc. Столбцы: сценарий, секунды, текущие и пиковые байты. До изменения:
```text
decimal 0.4023 99208 228969
science 0.3564 46252 249573
integer 0.1987 172904 212938
```
После:
```text
decimal 0.3521 95328 229014
science 0.3237 243844 250410
integer 0.1778 168920 212938
```
Одиночные измерения, не статистически подтверждённое ускорение.

## Soak
100 000 вычислений, после каждой партии GC; столбцы: партия, текущие и пиковые байты Python.
```text
1 256 296487
2 509 296487
3 706 296487
4 903 296487
5 1036 296487
seconds 4.835
```
Не является доказательством отсутствия утечек нативной памяти.
