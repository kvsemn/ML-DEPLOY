# 1 Собрать образы локально
docker build --build-arg MODEL_VERSION=v1.0.0 -t ml-service:v1 .
docker build --build-arg MODEL_VERSION=v1.1.0 -t ml-service:v2 .

# 2️ Запустить Blue (v1.0.0)
docker compose -f docker-compose.blue.yml up -d
curl http://localhost:8081/health  # Должно вернуть {"status":"ok","version":"v1.0.0"}

# 3️ Запустить Green (v1.1.0)
docker compose -f docker-compose.green.yml up -d
curl http://localhost:8082/health  # Должно вернуть {"status":"ok","version":"v1.1.0"}

# 4️ Запустить Nginx балансировщик
docker compose -f docker-compose.stack.yml up -d
curl http://localhost/health  # Проверка через Nginx, по умолчанию Blue

# 5️ Переключение трафика на Green
# - отредактировать nginx/nginx.conf: upstream ml_backend → server ml-green:8080
docker compose -f docker-compose.stack.yml restart nginx
curl http://localhost/health  # Теперь версия v1.1.0

# 6️ Проверка инференса через Nginx
curl -X POST http://localhost/predict -H "Content-Type: application/json" -d '{"x":[1,2,3]}'

# 7️ Rollback на Blue (при необходимости)
# - вернуть nginx/nginx.conf: upstream ml_backend → server ml-blue:8080
docker compose -f docker-compose.stack.yml restart nginx
curl http://localhost/health  # Вернется v1.0.0
