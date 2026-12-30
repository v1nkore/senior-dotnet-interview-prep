# Senior .NET Interview Prep

Единый публичный репозиторий для подготовки к Senior .NET backend-интервью: учебные проекты, алгоритмы, system design, актуальный план и материалы для пробных собеседований.

## Прогресс подготовки

[Подробный визуальный дашборд](docs/dashboard.md) · [Текущие метрики](docs/metrics.md) · [Очередь закрепления](docs/learning-queue.md)

![Общая картина подготовки](docs/assets/dashboard/overview.svg)

![Динамика устных оценок и самостоятельность](docs/assets/dashboard/progress.svg)

![Практика и критерии готовности](docs/assets/dashboard/practice.svg)

![Что в фокусе](docs/assets/dashboard/focus.svg)

![Карта тем](docs/assets/dashboard/topics.svg)

## Структура

- `docs/` — [обязательный месячный план](docs/month-plan.md), [текущие метрики](docs/metrics.md), [Applied AI](docs/applied-ai-track.md), карта покрытия и служебный банк интервью.
- `projects/` — практические .NET-проекты: runtime, ASP.NET Core, EF Core, Kafka, Redis, gRPC, тестирование, производительность, наблюдаемость и Kubernetes.
- `algorithms/` — задачи на структуры данных и алгоритмы на C#.
- `archive/` — прежние материалы, сохранённые только как история; они не являются текущей программой.

## Как работать

С 26 декабря действует [единая сессия из трёх частей](docs/training-process.md), уточнённая 30 декабря: изучение с постоянным Applied AI, усиленная исполняемая практика (компактная задача и запуск/эксперимент), разнообразное слепое интервью. [Цели контрольного цикла 5–7 встреч](docs/month-plan.md#контрольный-цикл-после-30-декабря). Незавершённые части переносятся; [очередь закрепления](docs/learning-queue.md) связывает слабые механизмы с повторной проверкой.

1. Изучить тему через соответствующий проект.
2. Запустить код и тесты самостоятельно.
3. Объяснить решения своими словами без конспекта.
4. Пройти слепое интервью: вопросы заранее не просматриваются.
5. Вернуть слабые темы через 1, 3 и 7 дней.

Текущая обязательная программа объединяет Senior .NET backend и Applied AI: .NET 10, C# 14, EF Core 10, PostgreSQL, Kafka/RabbitMQ, Redis, Docker/Kubernetes, CI/CD, observability, LLM API, RAG, tool calling/MCP, evals и AI security.

## Проверка

```bash
dotnet restore projects/PetProjects.sln
dotnet build projects/PetProjects.sln --configuration Release --no-restore
dotnet test projects/PetProjects.sln --configuration Release --no-build
```

Часть интеграционных сценариев требует Docker; требования указаны в README конкретного проекта.

## Приватность

Резюме, контакты, сопроводительные письма, идентификаторы аккаунтов, локальные настройки и токены намеренно исключены. Репозиторий рассчитан на публичный доступ.

