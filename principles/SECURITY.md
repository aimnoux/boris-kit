# Модель угроз · 8

Проследи путь данных и действий от входа до результата. Сверь границы доверия с действующими правилами и реализацией.

1. Укажи, что защищаем, кто вправе это читать или менять и где меняется уровень доверия.
2. Для каждого существенного риска запиши возможный ущерб, действующую защиту и способ убедиться, что она работает. Отметь, что пока остаётся открытым.
3. Проверь разрешённый и запрещённый случаи в изолированной среде на вымышленных данных. Если условий нет, опиши, чего не хватило.

Не включай секреты и реальные данные пользователей. Отделяй подтверждённые границы от предположений. При изменении доступа обновляй модель и [критерии ревью](../skills/review.md).

## English

Trace data and actions from input to outcome. Check trust boundaries against existing policy and implementation.

1. Identify what needs protection, who may read or change it, and where trust changes.
2. For each relevant threat, record its impact, the existing control, how to verify it and any remaining gap.
3. Check allowed and denied behavior in isolation with synthetic data. Report missing prerequisites.

Keep secrets and real user data out. Distinguish confirmed boundaries from assumptions. Revisit the model and [review criteria](../skills/review.md#english) when access changes.
