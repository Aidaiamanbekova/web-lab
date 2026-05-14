# Web Enumeration Lab

## Цель:
Найти скрытую директорию с флагом.

## Запуск:
docker build -t web-lab .
docker run -p 8000:8000 web-lab

## Задача:
Используя ffuf / gobuster, найди скрытые пути.

Пример:
ffuf -u http://localhost:8000/FUZZ -w /usr/share/wordlists/dirb/common.txt

Флаг находится в одной из директорий.
