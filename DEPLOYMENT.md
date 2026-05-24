# Деплой Django на Ubuntu 24.04 через Docker и Nginx

## 1. Подготовка VPS

1. Подключитесь к серверу:
   ```bash
   ssh ubuntu@YOUR_SERVER_IP
   ```
2. Обновите пакеты:
   ```bash
   sudo apt update && sudo apt upgrade -y
   ```
3. Установите Docker:
   ```bash
   sudo apt install -y ca-certificates curl gnupg lsb-release
   sudo mkdir -p /etc/apt/keyrings
   curl -fsSL https://download.docker.com/linux/ubuntu/gpg | sudo gpg --dearmor -o /etc/apt/keyrings/docker.gpg
   echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.gpg] https://download.docker.com/linux/ubuntu $(lsb_release -cs) stable" | sudo tee /etc/apt/sources.list.d/docker.list > /dev/null
   sudo apt update
   sudo apt install -y docker-ce docker-ce-cli containerd.io docker-compose-plugin
   ```
4. Проверьте Docker:
   ```bash
   sudo docker version
   sudo docker compose version
   ```
5. (Опционально) добавьте своего пользователя в группу docker:
   ```bash
   sudo usermod -aG docker $USER
   newgrp docker
   ```

## 2. Клонирование и подготовка проекта

1. Перейдите в рабочую директорию и клонируйте проект или загрузите файлы.
   ```bash
   cd /srv
   git clone <REPO_URL> transfer_site
   cd transfer_site
   ```
   Если вы уже скопировали проект напрямую, убедитесь, что на сервере находится корневая папка с `Dockerfile`, `docker-compose.yml` и папкой `transfer_site`.

2. Скопируйте пример `.env`:
   ```bash
   cp .env.example .env
   ```
3. Откройте `.env` и заполните значения:
   - `DJANGO_SECRET_KEY` — длинная случайная строка.
   - `DJANGO_ALLOWED_HOSTS` — домен сайта и IP. Для вашего проекта используйте:
     `visitviennaservice.com www.visitviennaservice.com 87.106.196.234`
   - `POSTGRES_PASSWORD` — безопасный пароль.
   - `DEFAULT_FROM_EMAIL` — email отправителя для Django.

4. Убедитесь, что папки существуют:
   ```bash
   mkdir -p transfer_site/staticfiles transfer_site/media letsencrypt/www
   ```

## 3. Запуск контейнеров

1. Соберите контейнеры и запустите сервисы:
   ```bash
   docker compose up -d --build
   ```
2. Проверьте статус:
   ```bash
   docker compose ps
   ```
3. Просмотрите логи, если нужно:
   ```bash
   docker compose logs -f web
   docker compose logs -f nginx
   ```

## 4. Проверка работы

1. Откройте в браузере IP-адрес сервера или домен:
   ```bash
   http://YOUR_SERVER_IP
   ```
2. Если сайт работает, тогда контейнеры настроены правильно.

## 5. Администрирование

1. Чтобы выполнить команды Django через Docker:
   ```bash
   docker compose exec web python manage.py createsuperuser
   docker compose exec web python manage.py makemigrations
   docker compose exec web python manage.py migrate
   ```
2. Чтобы перезапустить сервисы:
   ```bash
   docker compose restart
   ```
3. Чтобы остановить и удалить контейнеры:
   ```bash
   docker compose down
   ```

## 6. SSL / HTTPS с Certbot

1. Убедитесь, что DNS для `visitviennaservice.com` и `www.visitviennaservice.com` указывает на сервер `87.106.196.234`.
2. Разрешите порты `80` и `443` на сервере:
   ```bash
   sudo ufw allow 80/tcp
   sudo ufw allow 443/tcp
   ```
3. Запустите контейнеры:
   ```bash
   docker compose up -d --build
   ```
4. Запросите сертификат через `certbot` и веб-ровот:
   ```bash
   docker compose run --rm certbot certonly --webroot -w /var/www/certbot \
     -d visitviennaservice.com -d www.visitviennaservice.com \
     --email admin@visitviennaservice.com --agree-tos --no-eff-email
   ```
   Замените `admin@visitviennaservice.com` на реальный email.
5. Перезагрузите Nginx:
   ```bash
   docker compose exec nginx nginx -s reload
   ```
6. Проверьте HTTPS:
   - https://visitviennaservice.com
   - https://www.visitviennaservice.com

### Автоматическое продление сертификатов

Контейнер `certbot` в `docker-compose.yml` выполняет `certbot renew` каждые 12 часов. Дополнительно вы можете вручную протестировать продление:
```bash
docker compose run --rm certbot renew --webroot -w /var/www/certbot --dry-run
```

> После первого запроса сертификата `nginx` будет обслуживать сайт по HTTPS с автоматическим редиректом с HTTP.
