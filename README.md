
# SDLC Security Demo Project (Flask)

Навчальний демонстраційний проєкт для практичної роботи **«Інтеграція безпеки в SDLC»**.
Мета — показати, як впровадити вимоги безпеки, модель загроз, статичне (SAST) та динамічне тестування (DAST) у типовий цикл розробки.

## Швидкий старт (локально)

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
export FLASK_APP=src/app.py
export FLASK_ENV=development
export SECRET_KEY=dev-please-change-me
python src/db.py  # ініціалізація БД
flask run  # або: python src/app.py
```

Відкрийте: http://127.0.0.1:5000

## Структура
- `src/` — вихідний код Flask (наміри порушити безпечні практики для тренування сканерів).
- `docs/` — вимоги безпеки, модель загроз, реєстр ризиків, процеси SAST/DAST, аудит (заповнені).
- `.github/workflows/` — конвеєр CI/CD:
  - `tests.yml` — збірка і тести (етап SDLC перед безпекою);
  - `sast.yml` — **SAST** (Semgrep, Bandit) + **SCA** (pip-audit);
  - `codeql.yml` — **SAST** (CodeQL, опційно);
  - `secrets.yml` — **пошук секретів** (gitleaks);
  - `dast.yml` — **DAST** (OWASP ZAP baseline).
- `Dockerfile`, `docker-compose.yml` — контейнеризація.
- `Makefile` — корисні команди.

## Конвеєр безпеки (GitHub Actions)
Усі перевірки запускаються автоматично при `push`/`pull_request`. Звіти —
як **артефакти** збірки; SAST-результати (Semgrep, Bandit, CodeQL) — ще й у
вкладці **Security → Code scanning**.

| Workflow | Етап | Інструмент |
|----------|------|-----------|
| `tests.yml` | Build & Test | pytest |
| `sast.yml` | SAST + SCA | Semgrep, Bandit, pip-audit |
| `codeql.yml` | SAST | CodeQL |
| `secrets.yml` | Secrets | gitleaks |
| `dast.yml` | DAST | OWASP ZAP |

## Виправлені помилки шаблону
- **Dockerfile**: нечинний `CMD [...] && [...]` → контейнер не піднімав Flask.
- **Makefile** (`zap`): застарілий образ `owasp/zap2docker-stable` і втрачений
  перенос рядка → оновлено на `ghcr.io/zaproxy/zaproxy:stable`.
- **sast.yml**: `pip-audit -f sarif` — формат не підтримується → `json`/`columns`.
- **dast.yml**: ZAP у контейнері не діставався застосунку на `127.0.0.1` →
  запуск з `--network host` і очікування готовності.
Деталі — у `docs/audit-report.md`.

## Завдання студентів
Див. файл [`tasks.md`](tasks.md) — покроково для виконання і критерії оцінювання.

## Зауваження
Код містить **навмисні вразливості** (SQLi, XSS, слабка автентифікація, секрети у змінних оточення). Використовуйте лише в навчальних цілях.
