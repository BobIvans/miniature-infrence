# Krypton — типизированные решения и реестр функций

**Статус:** proposal-only implementation slice.  
**Владелец:** Miniature Inference.  
**Связанные PR:** #165 (TaskEnvelope / ActionGrant / ApprovalReceipt), #166 (Serpent policy core).

## Назначение

Chrome / Telegram / голос / вручную выбранный текст превращаются в один структурированный ActionPlan. Он описывает не только команду, но и контекст, scope, риск, бюджет, срок и способ проверки.

Схема: **ContextCard → ActionPlan → YES / EDIT / NO → typed decision receipt → Miniature policy review → отдельный ActionGrant → worker**.

Этот пакет реализует проверку плана и фиксацию типа решения как чистые функции. Он не добавляет scheduler, task ledger, EventStore, memory store, wallet или signer. Сохранение решения, выдача/отзыв ActionGrant, STOP, budget reservation и запуск worker принадлежат существующему Miniature control plane.

## Поля ActionPlan

- functionId, target, purpose, source и hash выбранного контекста;
- riskTier, точный список requiredScopes, reversible;
- estimatedCostEurMinor и maxSpendEurMinor;
- timeoutMs, idempotent, retryPolicy;
- validation, idempotencyKey, createdAt, expiresAt;
- actionDigest — SHA-256 неизменяемого payload.

План живёт не более 15 минут. Изменённый payload больше не соответствует digest и должен быть создан заново. Поля с API keys, cookies, passwords, private keys и seed phrases отклоняются.

## Решения

- **YES:** для локальных/читающих/предварительных действий создаёт решение APPROVED_FOR_MINIATURE_REVIEW. Это не worker grant и не dispatch.
- **EDIT:** старый digest больше не используется; нужно пересобрать и перепроверить ActionPlan.
- **NO:** статус REJECTED.
- Внешний или финансовый эффект (платёжный intent, order submission, публикация, wallet actions, расходы) требует STEP_UP_REQUIRED; этот модуль не создаёт разрешение и не отправляет транзакцию.

## Реестр функций

Каждая запись содержит typed input/output schema, owner service, required scopes, risk tier, timeout, retry policy, EUR budget cap, idempotency и статус тестов.

Поддерживаются только ограниченные предложения: выбранный контекст, чтение репозитория, allow-listed тесты, compute quote, read-only payment evidence, paper flashloan simulation, а также drafts для гостиничных услуг, прачечной и разрешённой коммерции.

## Коммерческие категории

Черновики допустимы для гостиничных услуг, прачечной, еды/доставки, water filters, stainless-steel coffee gear, стеклянных и обычных домашних товаров и SaaS. Категории cannabis/weed, контролируемых веществ, рецептурных лекарств, психоактивных smart-shop товаров, нерегулируемых добавок, ставок, деривативов, prediction-market orders и выпуска токенов блокируются. Unknown category получает REVIEW_REQUIRED; никакой checkout или отгрузка не запускаются.

## Важные ограничения

- MAX_PENDING_PROPOSALS=1000 означает верхний предел очереди предложений, а не 1000 работающих агентов.
- Начальная рекомендуемая параллельность — 3–5 активных workers после подключения настоящих Miniature grants и независимого evaluator.
- 10 ms не является гарантией полного голосового/AI цикла; это может быть только локальный enqueue/routing target.
- ChatGPT/Codex personal subscriptions и пользовательские бесплатные квоты не превращаются в перепродаваемый compute.
- Web3 transfer, borrowing, flashloan execution, token issuance, prediction/derivative orders и wallet signing отсутствуют в реестре.
- Все CI статусы должны относиться к конкретному commit SHA; TESTS_DEFINED в реестре не означает, что workflow уже прошёл.
