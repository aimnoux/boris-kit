# Измеримая оптимизация · 10

Применяй для улучшения конкретной характеристики. Возьми цель из запроса и [правил продукта](../principles/PRODUCT.md). Если она неоднозначна, уточни измеримый результат.

1. Определи метрику, начало и конец измерения, единицы, способ сравнения, порог успеха и бюджет попыток. Для каждой серии зафиксируй ревизию, среду, данные, начальное состояние и число прогонов.
2. Сними исходную серию. Сохрани наблюдения, включая неудачные попытки. Если замер невозможен, укажи, какое наблюдение нужно получить.
3. Найди узкое место по данным. Внеси одно проверяемое изменение. [Проверь корректность](verify.md) и повтори замеры в тех же условиях.
4. Сравни серии по выбранному критерию, покажи разброс и побочные эффекты. Не приписывай ускорение несопоставимым замерам.

Продолжай до цели, исчерпания бюджета или прекращения прогресса. Оставь воспроизводимый способ [повторить замер](../practices/routines.md) и честный вывод о достижении цели.

## English

Use for measurable improvements. Take the target from the request and [product decisions](../principles/PRODUCT.md#english). Clarify ambiguous success criteria.

1. Define the metric, start and end events, units, comparison method, target and attempt budget. Record revision, environment, inputs, initial state and run count for each series.
2. Measure the baseline. Retain observations including failed attempts. If blocked, identify the missing measurement.
3. Use evidence to locate a bottleneck. Make one testable change. [Verify correctness](verify.md#english) and repeat the measurement under the same conditions.
4. Compare both series using the agreed criterion, showing variability and tradeoffs. Avoid speedup claims across incomparable runs.

Stop at the goal, the agreed limit or lack of progress. Leave a [repeatable measurement](../practices/routines.md#english) and state whether the target was met.
