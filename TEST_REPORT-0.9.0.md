# 0.9.0 — фактические проверки
Восстановлено из контрольного ZIP 0.8.0: незапакованные изменения предыдущего запуска недоступны.
Python 3.13.5; 45 методов, 39 успешно, 6 пропущено (GUI). 0.352 с. compileall выполнен.
100000 вычислений: 4.936 с; tracemalloc peak 296487 байт, retained 1036 байт. Не измеряет нативную память Qt.
Wheel собран с --no-deps --no-build-isolation --ignore-requires-python; размер 15423 байт. Не проверена установка в целевой среде.
Проверка релизных условий: Python 3.14, PyQt6, оригинальные Oxygen и лицензии отсутствуют. Проверка ресурсов является предварительной, не удостоверяет происхождение.

## Журнал unittest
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
test_atomic_failure (test_release.ReleaseTests.test_atomic_failure) ... ok
test_injection (test_release.ReleaseTests.test_injection) ... ok
test_invalid_history (test_release.ReleaseTests.test_invalid_history) ... ok
test_unsigned_boundaries (test_release.ReleaseTests.test_unsigned_boundaries) ... ok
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
Ran 45 tests in 0.352s

OK (skipped=6)
```
