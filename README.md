# omd

Домашнее задание по классам 2.

Создание объявлений из JSON, проверка цены и цветной вывод текста с помощью миксина.

## Требования

- Python 3.12 или новее

## Установка зависимостей

Дополнительные библиотеки не нужны.

## Запуск

    python advert.py

При запуске выполняются тесты. Если ошибок нет, программа ничего не выводит.

## Проверка кода

Установка линтеров:

    python -m pip install flake8 pycodestyle mypy pylint

Запуск проверок:

    python -m flake8 advert.py
    python -m pycodestyle advert.py
    python -m mypy advert.py
    python -m pylint advert.py
