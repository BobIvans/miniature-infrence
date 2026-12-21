# Krypton — Adaptive Model Router, Provider Gateway & Evaluation

**Дата:** 2026-12-21  
**Статус:** ARCHITECTURE PROPOSAL / DISCOVERY ONLY  
**Приоритет исследования:** P3 — важный multiplier после утверждения execution и evaluator contracts  
**Владелец:** miniature-infrence единственного inference gateway / routing policy

## 1. Цель

Создать единый provider-neutral путь к локальным и внешним моделям, который выбирает подходящий endpoint по задаче, правам на данные, качеству, latency, доступности и стоимости.

Главная метрика — **accepted useful output per unit cost/time**, а не максимально возможное число токенов и не количество API-провайдеров.

Роутер не должен обещать «бесконечные бесплатные токены». Free tiers, квоты, модели, регионы и политики провайдеров меняются; это входные параметры с timestamp и сроком проверки, а не постоянная гарантия архитектуры.

## 2. Что в исходном материале стоит сохранить

В переписке предложены:
- локальный AMD/Ollama/vLLM endpoint плюс внешний Google AI Studio endpoint;
- параллельный запуск локального и облачного кандидата через Promise.all;
- единый API для разных coding harnesses;
- группы моделей по сложности рассуждения, скорости и типу coding tasks;
- fallback на другой deployment при 429 или временной недоступности;
- сравнение решений на benchmark и выборе наиболее полезного результата.

Это полезные направления. Однако приведённый TypeScript-фрагмент — лишь идея параллельного эксперимента: названия моделей/endpoint в нём не подтверждены как действующие API identifiers, а секретный API key нельзя помещать в browser bundle. Внешние вызовы должны идти через серверный gateway, который применяет auth, budget и data policy.

## 3. Capability registry

Для каждого deployment хранить версионируемую запись:

- provider_id, deployment_id, canonical_model_id, model_version/checkpoint;
- API protocol, endpoint family, region, account/tenant key reference;
- supported modalities, max context, structured output/JSON schema support;
- tool calling compatibility, parallel tool support, streaming behavior;
- prompt caching/context reuse properties, tokenizer and relevant limits;
- license/usage constraints and data processing policy;
- measured latency percentiles, effective throughput and availability;
- quality score by task family, last evaluation timestamp and benchmark version;
- unit prices, quota/rate policy, concurrency limit, cooldown state;
- local runtime/driver/GPU compatibility if deployment is local.

Не хранить plaintext credentials в registry. Хранить только secret reference; credential broker разрешает доступ после tenant, Goal и data-policy checks.

## 4. Task Profile и hard eligibility

Каждый запрос классифицируется по ограниченным признакам:

- task family: architecture, coding, test generation, code review, summarization, retrieval, translation, multimodal;
- required capabilities: tool use, strict JSON, long context, vision/audio, code execution support;
- sensitivity/data class: public, internal, confidential, user-private, regulated;
- quality threshold, deadline/latency target, cost cap, context requirement;
- provider allowlist/denylist, region constraints and user consent;
- tool side-effect class and idempotency contract.

Сначала hard filter. Роутер не имеет права отправить confidential/private data в deployment, который не разрешён политикой, даже если он дешевле или быстрее. Модель без нужного tool calling/JSON support не является fallback-кандидатом для задачи, требующей именно этих функций.

## 5. Routing pipeline

1. **Validate:** authenticate caller, resolve tenant, Goal/task, data policy, budget and permissions.
2. **Profile:** attach task family, context size, capability requirements and risk level.
3. **Filter:** remove incompatible, untrusted, exhausted, expired or disallowed deployments.
4. **Rank:** compare candidates using measured task quality, expected latency, reliability, cost and cache locality.
5. **Reserve:** atomically reserve request/concurrency/token budget; if reservation fails, do not dispatch.
6. **Dispatch:** route through one gateway with stable request_id and a bounded timeout.
7. **Normalize:** return common response/usage/error metadata while preserving model-specific tool semantics where required.
8. **Record:** store deployment/version, routing rationale, timing, usage, failure, cost and evaluation receipt.
9. **Evaluate:** sample eligible tasks into offline/shadow comparison; never duplicate sensitive production traffic without explicit permission.

Ranking should be policy-configurable and use measured data. Do not hardcode a universal weighted score until the benchmark corpus and owner preferences exist. Quality and capability are eligibility conditions; cost cannot compensate for a failed security or acceptance requirement.

## 6. Retry, fallback, cooldown and circuit breaker

Keep these concepts separate:

- **Retry:** same logical model group, possibly another healthy deployment.
- **Fallback:** different model group with equivalent required capabilities and quality floor.
- **Cooldown:** temporarily remove a failing deployment from routing.
- **Circuit breaker:** stop repeatedly sending traffic to a deployment with a sustained failure signal.

Failure handling:
- Honor provider Retry-After when present; otherwise use bounded exponential backoff with jitter.
- Retry only errors that are plausibly transient (selected rate limits, timeouts, transient server errors).
- Do not retry malformed requests, unsupported features, invalid model identifiers, policy denials or permanent auth/permission errors as if they were capacity failures.
- Use bounded attempts and an overall deadline; avoid retry loops in both SDK and gateway.
- If a provider call may have executed a side-effecting tool before the response was lost, reconcile tool receipts before retrying.
- Fallback only if the next model supports the same required tool schema, structured output and context requirements; record any quality downgrade.
- On no eligible route, return an explicit unavailable/approval-needed result rather than silently using an unapproved provider.

These patterns align with the documented LiteLLM separation between retry, fallback and cooldown, which uses failure type/status/Retry-After to make decisions.

## 7. Parallel experiments and shadow evaluation

The uploaded TypeScript snippet demonstrates a local-versus-cloud Promise.all experiment. Preserve the experiment pattern, not its unverified identifiers:

- send the same sanitized, deterministic benchmark input to two candidate deployments;
- record each response, version, elapsed time, cost and runtime environment;
- score both against the same tests/reference rubric;
- compare output quality and accepted result, not just tokens/second;
- use a shadow route when the secondary result should not affect the user-visible response.

For production requests, do not automatically double every call. Parallel execution can double cost, leak data to more providers and produce inconsistent tool side effects. Run it only on approved benchmark tasks or sanitized, non-sensitive traffic.

## 8. Evaluation corpus and metrics

Create a versioned Krypton task suite with:
- repository bug fixes where the expected behavior is testable;
- test-writing and regression detection;
- multi-file refactors with explicit invariants;
- API/tool calling tasks with schema and idempotency checks;
- context retrieval tasks with source attribution;
- planning tasks evaluated for scope, dependencies and measurable criteria.

Metrics:
- accepted task/patch rate and regression rate;
- unit/integration/security test pass rate;
- evaluator disagreement and human revision rate;
- tool-call success, malformed tool arguments and duplicate side effects;
- p50/p95/p99 latency, TTFT, inter-token latency and effective throughput;
- cost per accepted task and per verified artifact;
- context/cache hit ratio and input/output tokens;
- rate-limit frequency, retry overhead, failure recovery and availability.

Leaderboards such as public coding benchmarks can inform candidate discovery but do not replace the repository's own workload distribution, hardware and quality tests. An LLM-as-judge may help triage; deterministic tests and human acceptance remain authoritative.

## 9. Compare gateway approaches

| Approach | Advantages | Weaknesses | Recommended role |
|---|---|---|---|
| LiteLLM Router/Proxy | Existing OpenAI-compatible gateway, retries, fallbacks, cooldowns, load balancing and routing features | Separate service/configuration; feature behavior and version need pinning | **Fastest initial candidate** for provider aggregation proof |
| OpenRouter or another managed aggregator | Fast access to many models through a managed endpoint | External dependency, provider/route variance, data-policy and price review required | Optional BYOK/managed adapter, not source of truth |
| Direct provider adapters | Clear provider contracts, data path and provider-specific features | More integration work and repeated reliability logic | Keep for first-party or special-capability APIs |
| Custom Rust gateway | Tight integration with canonical scheduler, event ledger, policy and low overhead | High maintenance; must reimplement auth, retries, state, telemetry and compatibility | Only after measured limitations of existing tools |

Do not build a parallel gateway inside Cloudroom or add a second model registry outside miniature-infrence. The canonical model/capability directory and policy owner stay here.

## 10. Budget, secrets and privacy

- BYOK is an input option, not permission to store raw provider keys in UI state or repository.
- Keys live in an encrypted secret store and are only injected into the server-side provider adapter.
- Use per-tenant, per-Goal and per-provider budgets and concurrency reservations.
- Maintain global spend ceiling and a kill switch independent from the model being called.
- Never rotate keys or create accounts to evade rate limits or terms.
- Provider fallback is not permission to change data residency, use a new provider, or downgrade privacy class.
- Never route secrets, personal archives, private source files or regulated data to an external model without a valid explicit policy/permission.
- Record provider, model/version, region, task ID, policy decision, cost/usage and retention metadata with appropriate minimization.

## 11. Fastest validation path

**Stage 0 — inventory:** collect current provider/model metadata, pricing/quotas/permissions and existing gateway capabilities. No API dispatch.

**Stage 1 — offline routing simulation:** replay sanitized tasks against a static registry and synthetic provider health/429/timeout events. Verify deterministic routing and budget reservations.

**Stage 2 — one approved local endpoint:** compare a local AMD/Ollama/vLLM-compatible endpoint using a tiny offline coding corpus. Measure quality and resource usage.

**Stage 3 — one approved external provider:** send only non-sensitive test prompts through server-side gateway, with hard spend limit and explicit expiry.

**Stage 4 — A/B/shadow evaluation:** compare at most two eligible deployments on a small approved suite. Persist results and decide whether the quality/cost difference justifies extra complexity.

Inference dispatch and provider spend remain disabled under the current frozen scope until a separate GoalContract and owner approval.

## 12. Что отклонить или не считать фактом

- Free-tier provider lists and monthly credits age quickly; verify terms at selection and again before launch.
- A 429 fallback is not guaranteed to complete in milliseconds; Retry-After, cooldown, provider queue and network latency determine actual time.
- Parallel calls are not automatically faster in useful terms; they may increase cost and create duplicate side effects.
- Abliterated/uncensored model claims about coding score, refusal rate or negligible quality loss require reproducible independent evaluation. Lack of a refusal behavior is not a quality metric and does not change Krypton security policy.
- Token throughput alone is a poor proxy for accepted engineering output.

## 13. Источники и связи

- LiteLLM routing: https://docs.litellm.ai/docs/routing
- LiteLLM retry/fallback/cooldown semantics: https://docs.litellm.ai/docs/router/learn/reliability
- Existing Krypton active scope/frozen limits: ../roadmap/ACTIVE_SCOPE.md
- Unified portfolio architecture: KRYPTON_SECURE_AGENT_WALLET_MEMORY_WEB3_ARCHITECTURE_RU.md
- Future inference/evaluation directions: ../FUTURE_IDEAS_REGISTER_RU.md
- Hybrid execution contract: KRYPTON_HYBRID_AGENT_EXECUTION_FABRIC_RU.md
- PR/evaluator contract: KRYPTON_ISOLATED_PR_FACTORY_ARENA_RU.md

**Decision:** start with an existing routing gateway and a reproducible local evaluation set. Build a custom Rust routing service only if measured integration, latency, privacy or policy needs justify it.