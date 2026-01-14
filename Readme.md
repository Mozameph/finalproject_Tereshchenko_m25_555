# ValutaTrade Hub
CLI приложение для взаимодействия с криптопортфелем.
## Возможности
* Торговля фиатными валютами
* Торговля криптовалютами
* Регистрация и аутентификация пользователей
* Мультивалютный портфель и его просмотр
* Реальные текущие курсы валют благодаря API

## Установка
Установка зависимостей и активация виртуального окружения:

`poetry install`

`poetry shell`

Добавить API-ключ для обновления курсов:

`export EXCHANGERATE_API_KEY='ab429e9ef628377e0549ede3'`

## Использование
Команды вводить в виде:

`poetry run python main.py команда`

Например:

`poetry run python main.py login --username egor --password 1234`

Справка: `help`


Регистрация: 

`register --username egor --password 1234`

Авторизация:

`login --username egor --password 1234
`

Выход из ЛК:

`logout`

Взаимодействие с портфелем:

`show-portfolio`

`show-portfolio --base USD`

Покупка:

`buy --currency SOL --amount 0.50`

Продажа:

`sell --currency SOL --amount 0.50`

Узнать курс:

`get-rate --from USD --to SOL`

Список валют:

`list-currencies
`
Обновить все курсы:

`update-rates`

Показать все курсы:

`show-rates`

Показать курс конкретной валюты:

`show-rates --currency SOL`

## Asciinema
https://asciinema.org/a/jfrmG1bZr7VHRsIY
