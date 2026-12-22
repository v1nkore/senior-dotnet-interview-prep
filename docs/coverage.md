# Карта покрытия

Карта связывает темы интервью с практикой. Банк вопросов находится в `interview-bank.md`, а исходники — в `../projects` и `../algorithms`.

| Блок | Основная практика | Проверяемый результат |
|---|---|---|
| C# и runtime | `projects/TtlCache`, `projects/PerfLab` | память, GC, типы, аллокации, измерения |
| Async и concurrency | `projects/TtlCache`, `projects/AspNetLab` | гонки, атомарность, cancellation, backpressure |
| ASP.NET Core | `projects/AspNetLab` | pipeline, DI, ошибки, background workers |
| EF Core и SQL | `projects/EfCoreLab` | tracking, N+1, concurrency, индексы, планы запросов |
| SOLID и паттерны | `projects/SolidMap` | выбор паттерна по проблеме, компромиссы |
| DDD, Clean, CQRS | `projects/CleanLab` | границы, инварианты, зависимости, события |
| Микросервисы и брокеры | `projects/OrderFlow` | Outbox, Inbox, Saga, Kafka, идемпотентность |
| REST и gRPC | `projects/GrpcLab`, `projects/AspNetLab` | контракты, deadline, streaming, совместимость |
| Redis и кэширование | `projects/RedisLab`, `projects/TtlCache` | cache-aside, stampede, TTL, инвалидация |
| Docker, Kubernetes, CI/CD | `projects/K8sLab`, `.github/workflows/ci.yml` | Pod, Deployment, Service, probes, rollout |
| Тестирование | `projects/TestingLab` и тесты остальных проектов | unit, integration, Testcontainers, гонки |
| Производительность | `projects/PerfLab` | профилирование, BenchmarkDotNet, нагрузка |
| Наблюдаемость | `projects/ObservabilityLab`, `projects/OrderFlow` | logs, metrics, traces, propagation |
| System design | `projects/SystemDesign` | платёжный шлюз, webhooks, лента, уведомления; пользовательская задача, метрика результата и стоимость решения |
| Behavioral | `projects/Behavioral` | STAR, решения, конфликты, инциденты; приоритеты и влияние на продукт |
| Алгоритмы и коллекции | `algorithms` | сложность, массивы, строки, списки, деревья |
| Security | банк + code review практических API | OAuth/OIDC, JWT, OWASP API, secrets, audit |
| Сети и Linux | банк + диагностика контейнеров | DNS, TCP/TLS, timeout, connection pool |
| Delivery и legacy | банк + CI + миграционные сценарии | совместимые изменения, rollback, feature flags |
| Applied AI для backend | `docs/applied-ai-track.md`, план `projects/AiAssistantLab` | LLM API, RAG, tool calling, evals, стоимость и AI security |

Тема считается закреплённой после двух самостоятельных ответов в разные дни и одного применения в коде, SQL или проектировании.

Аудит 17 декабря: по [журналу](progress.md), [метрикам](metrics.md) и [последнему mock](interviews/2026-12-17.md) у каждого из 19 технических блоков есть хотя бы одно документированное обсуждение или попытка. Это **19/20 по минимальному критерию «затронуто»**; Applied AI не начат. Старые `17/20` на 17 ноября были помечены как «системно затронуто» без перечня незасчитанных блоков, поэтому не сопоставляются напрямую. Количество закреплённых блоков по строгому критерию выше пока не подсчитано.

Повтор 18 декабря ([срез](interviews/2026-12-18.md)): правильный ответ на новый пример struct/class, корректное уточнение по платежу без идемпотентности, частичные решения Redis и WebhookProcessor, устный дизайн конкурентного теста с PostgreSQL. Новые блоки не открылись: охват остаётся 19/20, строгое закрепление всех тем не подсчитано; независимая компиляция и integration-тест не подтверждены.

Сессия 19–20 декабря ([срез](interviews/2026-12-19.md)): углублены TCS/Lazy/GetOrAdd, Retry/cancellation, условная SQL-агрегация, Outbox, порядок событий, EF Core, Circuit Breaker и версии кэша. Устное понимание не означает подтверждённый код; охват 19/20 без изменений.

Сессия 21 декабря ([срез](interviews/2026-12-21.md)): устный повтор Retry, самостоятельная SQL-сдача с доработкой и развёрнутый system design генерации PDF/ZIP с подсказками. Отмечены прогресс условной агрегации и восстановления после отказов, пробелы в атомарном владении, очередях, оценке нагрузки и HTTP-идемпотентности. Запуск SQL, C# и integration-теста не подтверждён; охват 19/20 без изменений.

Дополнительная сессия 21 декабря ([срез и ретроспектива](interviews/2026-12-21-evening.md)): исправленный ImportAsync с 8/8 сценариями ведущего запущен кандидатом на .NET 10; SQL с тремя таблицами после разбора проверен ведущим на SQLite, не PostgreSQL. В повторе самостоятельно предложен HTTP idempotency key, UNIQUE и UPDATE по владельцу — после уточнения сценариев. Новые блоки не открылись, охват 19/20; корректная первая самостоятельная сдача и конкурентный integration-тест не подтверждены.

Сессия 22 декабря ([срез](interviews/2026-12-22.md)): новая C# сверка платежей доведена после исправления отмены, новый SQL запрос доведён после замечаний, конкурентный захват задачи описан концептуально. C# и SQL не запускались; конкурентный PostgreSQL integration-тест остаётся непроверенным. Охват 19/20 без изменений.

Applied AI — двадцатый обязательный блок общей карты. Готовность к расширенной цели не считается полной без практики LLM API, RAG, tools/MCP, evals, эксплуатации и AI security.


Аудит последних шести встреч 17–22 декабря выявил перекос: SQL и сценарии надёжности повторялись почти каждый раз, тогда как Kubernetes, Kafka и практическая observability почти отсутствовали. Статус 19/20 означает лишь, что темы когда-либо обсуждались; частота и независимая проверка по текущему окну показаны в [аудите ротации](interviews/topic-rotation.md).

Дополнительная [сессия 22 декабря](interviews/2026-12-22-evening.md) охватила 11 разных core-блоков 13 устными вопросами: C#/runtime, ASP.NET Core, SOLID/паттерны, брокеры, REST/gRPC, Docker/Kubernetes/CI/CD, observability, performance, behavioral, security, сети/Linux. Это контакт с темами, а не подтверждение самостоятельного владения. EF Core/SQL и Applied AI сегодня не проверялись. Code review 9/10; неполный черновик endpoint около 3/10, кандидат отказался дописывать live coding (завершённое решение 0/10 по его просьбе). Инцидент Kafka lag задан, но не оценён. Общий охват 19/20 без изменений.
