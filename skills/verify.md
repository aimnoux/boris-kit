# Проверка результата · 4

Применяй после изменения поведения и при просьбе проверить работу. Выбери ближайшие инструкции для затронутой части проекта.

1. По [критериям продукта](../principles/PRODUCT.md) установи исходные условия, действие, наблюдаемый эффект и признак провала. Найди, где виден именно конечный результат.
2. Используй доступную тестовую среду и вымышленные данные. Запусти штатные проверки и пройди путь от входа до эффекта через реальный интерфейс проекта. Отдели то, что проверено с заменой зависимостей, от полного прогона.
3. Попробуй сломать изменение. Выбери релевантный граничный случай, повтор действия или прерывание. Сверь итоговое состояние, включая побочные эффекты.
4. При сбое зафиксируй минимальное воспроизведение. При запросе только на проверку оставь проект без изменений. Если поручено исправление, устрани причину и повтори оба сценария. Освободи только ресурсы, созданные тобой для проверки.

Покажи способ повтора, ожидание и наблюдение. Отдельно отметь успехи, сбои и пропущенные проверки. Если запуск невозможен, дай точное ручное действие и ожидаемый результат. Успешная сборка сама по себе не подтверждает сценарий.

## English

Use after behavior changes or when asked to verify work. Follow the closest applicable project instructions.

1. From [product criteria](../principles/PRODUCT.md#english) identify starting conditions, action, observable effect and failure signal. Find where to observe the final outcome.
2. Use an available test environment and synthetic data. Run existing checks and exercise the real interface from input to outcome. Distinguish tests using substitutes from end-to-end runs.
3. Try to break the change with a relevant boundary case, repeated action or interruption. Check final state and side effects.
4. Capture minimal reproduction steps for failures. For verification-only requests, leave the project unchanged. When asked to fix, address the cause and rerun both flows. Release only resources you created for testing.

Report reproduction steps, expected and observed results. Distinguish passed, failed and unverified. If blocked, give the exact manual check and expected result. A successful build alone cannot confirm the flow.
