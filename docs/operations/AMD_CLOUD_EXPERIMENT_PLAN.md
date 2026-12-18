# Исторический cloud experiment plan — FROZEN

Старые provider/credit/SKU assumptions больше не являются действующей инструкцией. Следующая кампания должна опираться на новый owner-approved manifest для четырёх ускорителей.

До утверждения manifest запрещены:
- создание/включение инстансов;
- загрузка checkpoint или создание оплачиваемого storage;
- оплачиваемые API и benchmark runs;
- изменение бюджета или срока эксперимента.

В manifest обязательно указать provider/region, точный SKU и количество устройств, rate, credit, storage/network charges, host RAM/CPU, model/checkpoint/licence, runtime, max spend, duration, teardown и rollback.

См. [исполнительный бриф](../REPO_EXECUTION_BRIEF_RU.md), [нейтральный execution profile](../roadmap/ACTIVE_EXECUTION_PROFILE.json) и [реестр будущих идей](../FUTURE_IDEAS_REGISTER_RU.md).
