# Прогресс подготовки Senior .NET

[Метрики](metrics.md) · [Очередь закрепления](learning-queue.md) · [План](month-plan.md) · [Applied AI](applied-ai-track.md)

![Общая картина](assets/dashboard/overview.svg)

![Динамика и самостоятельность](assets/dashboard/progress.svg)

![Практика и готовность](assets/dashboard/practice.svg)

![Что в фокусе](assets/dashboard/focus.svg)

![Карта тем](assets/dashboard/topics.svg)

## Подробности по темам (при необходимости)

<details>
<summary>C# и runtime — Средний · охват: Высокий</summary>

**Доказательства:** struct/class повтор 10/10 18.12; variance 9/10 23.12, GC 8/10 22.12; IAsyncEnumerable 7/10 24.12; ValueTask 28.12 учебно разобран; отложенный ValueTask 10/10 S 30.12

**Следующий контроль:** GC roots, Span/Memory, disposal, deferred execution, ValueTask; независимый fast path и single consumption; using lifetime при возврате Task (7/10 после уточнения 30.12)

</details>

<details>
<summary>Async и concurrency — Средний+ · охват: Высокий</summary>

**Доказательства:** sync-over-async, WhenAll, Retry устно 9/10 21.12, GetOrAdd/Lazy после разбора; импорт запущен после ревью; HTTP cancellation 10/10 28–29.12; Task как общий результат 10/10 S 30.12

**Следующий контроль:** самостоятельная bounded concurrency, общий Task, cancellation, атомарное удаление и повтор; test overlap/TCS, Q10 недостаточно валиден; Dispose после await, корректное завершение ресурсов

</details>

<details>
<summary>ASP.NET Core — Хороший · охват: Высокий</summary>

**Доказательства:** DI scopes, HttpClientFactory, middleware 10/10 23.12, authorization 9/10 22.12; Options/Snapshot/Monitor 10/10 28–29.12; response started 8/10 после уточнения 30.12

**Следующий контроль:** config precedence 5/10 24.12, background services, API edge cases

</details>

<details>
<summary>EF Core и SQL — Неравномерный · охват: Высокий</summary>

**Доказательства:** N+1, projection, rowversion, составные индексы, deadlock 8/10 и primary/replica 9/10 26.12; агрегаты стали лучше; изоляция PostgreSQL 9/10 28–29.12; учебный ExecuteUpdate разобран; отложенный tracking/AsNoTracking 10/10 S и транзакция 10/10 30.12; SQL 7 → 10 после замечаний, SQLite PASS

**Следующий контроль:** tracking/ExecuteUpdate 5/10 23.12, SQL на реальной PostgreSQL, окна, дата среза, VACUUM, EXPLAIN; identity resolution и DDL locks отдельным валидным контролем; порядок WHERE/FROM, LEFT JOIN и проверка первой сдачи на PostgreSQL

</details>

<details>
<summary>SOLID и паттерны — Средний · охват: Средний</summary>

**Доказательства:** принципы, Strategy и правила тарифа 8/10 22.12 после уточнения

**Следующий контроль:** выбор простого решения, зависимости, компромиссы

</details>

<details>
<summary>DDD, Clean, CQRS — Средний · охват: Средний</summary>

**Доказательства:** границы, direction of dependencies, command/query; DDD 7/10 23.12 после уточнения; бизнес-read model обсуждена после ответа 7/10 28–29.12; границы агрегата 7/10 30.12

**Следующий контроль:** инварианты агрегата, разделение моделей, самостоятельное применение; актуализация проекции независимо; транзакционные инварианты, не только объём коллекции

</details>

<details>
<summary>Микросервисы и брокеры — Неравномерный · охват: Высокий</summary>

**Доказательства:** идемпотентность, Outbox, Circuit Breaker, отказ провайдера; HTTP idempotency 10/10 21.12; RabbitMQ 7/10 22.12; Kafka offset/redelivery 10/10 28–29.12; RabbitMQ prefetch 9/10 30.12

**Следующий контроль:** Kafka compaction 2/10 26.12, partitions, routing/confirm, ACK после commit, ordering; доставлено без ACK, tuning

</details>

<details>
<summary>REST и gRPC — Средний+ · охват: Средний</summary>

**Доказательства:** HTTP Content-Type/Accept 8/10 23.12, ETag 8,5/10 24.12, Protobuf 8,5/10 после уточнения; отмена при отключении клиента 10/10 28–29.12; keyset 10/10, client streaming 9/10 30.12

**Следующий контроль:** deadline 7/10 25.12, propagation и cancellation, streaming/backpressure

</details>

<details>
<summary>Redis и кэширование — Средний · охват: Высокий</summary>

**Доказательства:** cache-aside, версии, TTL, lease 7/10 18.12, гонка кэша 8/10 23.12 (повтор); RDB/AOF учебный контроль после объяснения 30.12

**Следующий контроль:** eviction 4/10 25.12, SET NX PX, уникальный токен, compare-and-delete, atomic versions/fencing; RDB/AOF 3/10 28–29.12 — изучить durability/проверить; независимый RDB/AOF повтор

</details>

<details>
<summary>Docker, Kubernetes, CI/CD — Базовый–средний · охват: Средний</summary>

**Доказательства:** requests/limits 8/10 24.12, Docker permissions 8,5/10 23.12, selector/probes после уточнений; HPA по глубине очереди 10/10 28–29.12; Docker build cache 10/10 после уточнения, graceful shutdown 9/10 30.12

**Следующий контроль:** Service 6/10, probes 6/10 25.12, rollout, NetworkPolicy, digest promotion, build secrets; внешняя метрика/KEDA, предел downstream

</details>

<details>
<summary>Тестирование — Средний · охват: Средний</summary>

**Доказательства:** InMemory 10/10 18.12, fake time/параметр 10/10 23.12, Validate 2/2 собственных теста 25.12; CalculateDowntime тестовые сценарии предоставлены ведущим, запуск не подтверждён

**Следующий контроль:** конкурентная реальная PostgreSQL, test cases до сдачи, контракты; Q10 3/10 с неудачной постановкой: отдельно воспроизводимый тест перекрытия

</details>

<details>
<summary>Производительность — Средний · охват: Средний</summary>

**Доказательства:** GC и профилирование 8/10 22.12, асинхронность, bottleneck; benchmark 8/10 30.12

**Следующий контроль:** Npgsql pool 4/10 22.12, starvation, allocation profiling, интерпретация метрик; Release/JIT/прогрев/репрезентативные метрики

</details>

<details>
<summary>Наблюдаемость — Хороший · охват: Средний</summary>

**Доказательства:** trace/span, p99 8,5/10 22.12, cardinality и histogram 9/10 24–25.12; error rate 10/10 28–29.12

**Следующий контроль:** измерение SLO, инструментальная сквозная диагностика

</details>

<details>
<summary>System design — Средний · охват: Средний</summary>

**Доказательства:** PDF/ZIP 6,5/10 21.12 с подсказками, аудит 8/10 24.12; короткий бизнес-дашборд 7/10, read model объяснена; изоляция платежей/отчётов 8,5/10 30.12

**Следующий контроль:** самостоятельный новый дизайн с нагрузкой, SLO, durable work и стоимостью; межсервисная актуализация/время устаревания; общие зависимости, bulkhead и лимиты

</details>

<details>
<summary>Behavioral — Хороший · охват: Высокий</summary>

**Доказательства:** реальный коммерческий опыт; SMS 8,5/10, интеграция 8/10 26.12

**Следующий контроль:** 2–3 минуты STAR, личный вклад, проверенные результаты, менторинг

</details>

<details>
<summary>Алгоритмы и коллекции — Базовый · охват: Низкий–средний</summary>

**Доказательства:** two-sum, оценка сложности, два указателя после правок; mutable record key 8/10; прикладной CalculateDowntime 7 → 8,5/10

**Следующий контроль:** первая корректная сдача timed, отдельная алгоритмическая практика на паузе; составные краевые сценарии, стабильность ключей

</details>

<details>
<summary>Security — Неравномерный · охват: Средний</summary>

**Доказательства:** object-level authorization 10/10 22.12, SSRF распознан в mock; webhook whitelist и сверка статуса 6/10 28–29.12; HMAC/replay разобраны учебно 30.12

**Следующий контроль:** JWT rotation 5,5/10, PKCE обучение 25.12, CORS 3/10 26.12, HMAC/CSRF/XSS; HMAC подпись, replay, независимый сценарий; независимое воспроизведение HMAC

</details>

<details>
<summary>Сети и Linux — Базовый · охват: Средний</summary>

**Доказательства:** базовые логи/TCP-диагностика, HttpClientFactory

**Следующий контроль:** TLS hostname 4/10, df/du 2/10 26.12, nginx вопрос снят, DNS/TCP/TLS/HTTP; TCP refused vs timeout 4/10 30.12, диагностические шаги

</details>

<details>
<summary>Delivery и legacy — Средний · охват: Средний</summary>

**Доказательства:** expand-contract 8,5/10 23.12, feature flags, rollback; индексная диагностика после завершённой миграции 7/10 (пересмотр), блокировка во время DDL объяснена

**Следующий контроль:** immutable artifact, совместимость старых реплик, проверка rollback и миграций; диагностика конкретной фазы DDL

</details>

<details>
<summary>Applied AI — Вводный, учебный · охват: Начат</summary>

**Доказательства:** вводный вопрос 9/10 23.12; 28.12 учебно: контекст, токены, structured outputs, риски ввода; 30.12 учебно RAG, embeddings, chunking

**Следующий контроль:** базовые LLM/API, RAG, tools/MCP, evals, безопасность; мини-практика параллельно core; независимое воспроизведение и первая мини-интеграция; проверить retrieval/chunking и предыдущий контекст

</details>

> Источник: `metrics.md`. Охват не равен готовности, оценки устных блоков несопоставимы напрямую между выборками. Applied AI — отдельный учебный трек.

Обновляется командой `python3 scripts/generate-prep-dashboard.py` после изменения метрик.
