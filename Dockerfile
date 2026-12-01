FROM composer:2 AS composer
FROM php:8.4-apache
RUN apt-get update && apt-get install -y --no-install-recommends libonig-dev \
    && docker-php-ext-install -j"$(nproc)" pdo_mysql mbstring \
    && a2enmod rewrite headers \
    && rm -rf /var/lib/apt/lists/*
COPY --from=composer /usr/bin/composer /usr/local/bin/composer
WORKDIR /var/www/html
COPY docker/apache/vhost.conf /etc/apache2/sites-available/000-default.conf
COPY docker/php/php.ini /usr/local/etc/php/conf.d/helpdesk.ini
COPY composer.json ./
COPY src/ ./src/
COPY public/ ./public/
COPY templates/ ./templates/
RUN composer dump-autoload --no-dev --optimize --no-interaction \
    && chmod -R a+rX /var/www/html
