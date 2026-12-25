# Ревью и сопровождение изменений · 9

Перед сдачей существенного изменения проверь его отдельно от реализации. При запросе только на ревью ограничься выводами.

1. Определи исходное состояние, границы правки и затронутые пути. Учти новые файлы, локальные изменения и подготовленные к коммиту правки. Отдели чужую работу.
2. Проследи поведение от входа до результата. Проверь совместимость, обработку ошибок, [границы доступа](../principles/SECURITY.md) и пробелы в тестах. Для каждой проблемы укажи место, условие, последствия и способ проверки. Самые серьёзные поставь первыми.
3. Если поручено сопровождение, разбери замечания и сбои сборки. Исправь подтверждённые причины в согласованных пределах. Повтори затронутые проверки и [сценарий](verify.md), затем проверь итоговую разницу. При отсутствии прогресса сообщи, что мешает.
4. Если есть автоматическое ревью в CI, используй его результаты для той же ревизии. Иначе проведи локальную проверку. Отдельно укажи, какие замечания закрыты, что осталось и чьё одобрение нужно.

Соблюдай правила проекта для одобрения и слияния. Вывод ревью не даёт разрешения публиковать, одобрять или сливать изменения.

## English

Review substantial changes separately from implementation before handoff. For review-only requests, return findings without edits.

1. Establish the base, scope and affected paths. Include new, staged and unstaged work. Distinguish other people's edits.
2. Trace behavior from input to outcome. Check compatibility, error handling, [access boundaries](../principles/SECURITY.md#english) and test gaps. For each issue give a location, trigger, impact and reproduction. Lead with the most serious.
3. When asked to shepherd a change, address review feedback and build failures. Fix confirmed causes within scope. Rerun affected checks and [verify the flow](verify.md#english), then review the final diff. Report blockers if progress stalls.
4. Use automated CI reviews for the same revision when available. Otherwise review locally. List resolved and outstanding items and identify any required approver.

Follow project approval and merge rules. A review verdict grants no permission to publish, approve or merge.
