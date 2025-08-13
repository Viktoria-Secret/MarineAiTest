---

## ADR — Decisions (Web Version)

**ADR‑0001: Базовый стек MarineAI Web**

* Frontend: Next.js 15 (App Router) + React, UI: shadcn/ui + Tailwind
* Backend: FastAPI (Python)
* БД: Postgres 16/17 + pgvector
* Хранилище: AWS S3 (или совместимое, напр. MinIO в облаке)
* Документы: PyMuPDF + Unstructured + PaddleOCR + Tesseract
* Веб‑поиск (fallback): Tavily API + SerpAPI
* Контейнеризация: Docker Compose для dev, деплой через облачный PaaS/IaaS
* Хостинг: Vercel (web) + Railway/Fly/Hetzner (API/DB/S3)

**ADR‑0002: Multi-tenant**

* Изоляция данных по аккаунтам/судам, roles RBAC (owner/admin/engineer), signed URLs, audit‑лог.

**ADR‑0003: Retrieval‑first**

* Ответ только при наличии релевантных источников; fallback в веб по запросу или при низкой уверенности.

---

## Engineering Playbook (Web-Only)

### Процесс

* Trunk-based Development, короткие ветки, CI/CD, staging и prod в облаке.
* PR-шаблоны, DoR/DoD, автотесты, линтеры, rag-eval.

### Environments

* Dev: docker-compose локально
* Staging: автодеплой в облаке
* Prod: ручное промоутирование

### Качество

* Тесты: unit/integration/E2E (Playwright)
* RAG-eval: синтетический + ручной набор

### Безопасность

* RBAC, PII-маскирование, presigned uploads, antivirus-хуки.
