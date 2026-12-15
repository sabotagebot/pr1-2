# DAST: процес тестування

## Інструмент
**OWASP ZAP** (baseline scan) — пасивне та базове активне сканування
працюючого застосунку ззовні, без доступу до коду.

## Процес
1. Запустити застосунок: `docker-compose up -d app` / `make up` (локально)
   або автоматично в CI (`.github/workflows/dast.yml`).
2. Запустити сканування: `make zap` або CI-воркфлоу (ZAP у контейнері з
   мережею host націлюється на `http://127.0.0.1:5000`).
3. Звіти (`zap.html`, `zap.md`, `zap.json`) зберігаються у `reports/zap/`
   (локально) та як артефакт `zap-report` (у CI).
4. Внести підсумки нижче: знайдені проблеми, рівні ризику, план виправлень.

## Що очікувано виявляє baseline-скан
- Відображений XSS на `/echo` (активне правило).
- Відсутні заголовки безпеки: Content-Security-Policy, X-Content-Type-Options,
  X-Frame-Options, Strict-Transport-Security.
- Cookie сесії без прапорців `HttpOnly`/`Secure`/`SameSite`.
- Можливі індикатори SQL-ін'єкції на `/search` (при активному режимі `-a`).

## Результати сканування (заповнюється за звітом ZAP)
| Alert | Рівень (ZAP) | URL | Статус |
|-------|--------------|-----|--------|
| Reflected XSS | High | /echo | до виправлення |
| Content Security Policy відсутній | Medium | усі | до виправлення |
| Missing X-Content-Type-Options | Low | усі | до виправлення |
| Cookie без HttpOnly | Low | /login | до виправлення |

> Точні назви алертів, кількість і рівні взяти з HTML/JSON-звіту ZAP після
> прогону конвеєра і звірити з таблицею вище.

## Виправлення
- XSS → екранування + Content-Security-Policy.
- Заголовки → додати через `@app.after_request` (напр. Flask-Talisman).
- Cookie → `app.config` з `SESSION_COOKIE_HTTPONLY/SECURE/SAMESITE`.
Після виправлень повторити скан — відповідні алерти мають зникнути.
