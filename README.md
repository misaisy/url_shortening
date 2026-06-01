# URL Shortening

Мини-сервис сокращения ссылок.

## Запуск

python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python run.py

Сервер: http://127.0.0.1:8000
Swagger: http://127.0.0.1:8000/docs

## Хендлеры

### Создать ссылку

curl -X POST http://127.0.0.1:8000/links -H "Content-Type: application/json" -d '{"original_url": "https://example.com"}'

### Создать со своим кодом

curl -X POST http://127.0.0.1:8000/links -H "Content-Type: application/json" -d '{"original_url": "https://example.com", "custom_code": "mycode"}'

### Перейти по ссылке

Открыть в браузере: http://127.0.0.1:8000/mycode