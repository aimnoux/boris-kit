# Регулярная работа · 5

Выбери повторяющуюся задачу, для которой в проекте есть проверяемый результат. Используй подходящий запрос ниже и подставь реальные источники и условия проекта. Если пользы пока нет, отложи расписание.

**Стабильность.** По доступной истории проверок найди разные результаты на одной ревизии в сопоставимых условиях. Приведи подтверждения, отдели известные сбои и предложи способ воспроизведения.

**Актуальность.** Сверь описанный запуск и проверку с текущим проектом. Укажи расхождения, их последствия и минимальную правку.

**Производительность.** Повтори [согласованный замер](../skills/optimize.md). При ухудшении найди самый дорогой этап. Если условия изменились, предложи новую точку отсчёта.

Сначала выполни один безопасный ручной прогон. Зафиксируй входные данные, ожидаемый результат, условие остановки и место отчёта. Согласуй частоту, часовой пояс, лимиты и допустимые действия. По умолчанию достаточно отчёта. Для исправлений нужны оговорённые границы и повторная проверка.

Если владелец разрешил расписание, используй доступный планировщик, проверь следующее срабатывание и покажи, как отключить задачу. Иначе оставь воспроизводимый ручной запрос. Различай подготовленную, запланированную и успешно выполненную задачу.

## English

Choose recurring work with an observable outcome. Adapt a request below to actual project data and constraints. Skip scheduling if the benefit is unclear.

**Stability.** Find inconsistent checks on the same revision under comparable conditions. Cite evidence, separate known failures and propose reproduction steps.

**Freshness.** Compare documented setup and verification with current behavior. Identify drift, impact and the smallest correction.

**Performance.** Repeat the [agreed measurement](../skills/optimize.md#english). For regressions, locate the most expensive step. If conditions changed, propose a new baseline.

Start with one safe manual run. Record inputs, expected outcome, stop condition and report destination. Agree on frequency, time zone, limits and allowed actions. Default to reporting. Repairs require agreed scope and rechecking.

With explicit permission, use the available scheduler, verify the next run and explain how to disable it. Otherwise leave a repeatable manual request. Distinguish a prepared task, a scheduled task and a successful run.
