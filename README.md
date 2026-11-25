# scrapy_parser_pep

Парсер документации PEP на Scrapy.

Парсер собирает информацию обо всех PEP с официального сайта [peps.python.org](https://peps.python.org/), сохраняет данные в CSV-файл и формирует сводку по статусам документов.

## Как запустить проект

Клонировать репозиторий и перейти в него:

```bash
git clone git@github.com:Kirullk/scrapy_parser_pep.git
cd scrapy_parser_pep
```

Создать и активировать виртуальное окружение:

```bash
python -m venv venv
```

Для Linux и macOS:

```bash
source venv/bin/activate
```

Для Windows:

```bash
source venv/Scripts/activate
```

Установить зависимости из файла `requirements.txt`:

```bash
pip install -r requirements.txt
```

Запустить парсер:

```bash
scrapy crawl pep
```

## Результаты работы

После запуска парсера в директории `results/` будут созданы два CSV-файла:

- `pep_<дата-время>.csv` — содержит информацию обо всех найденных PEP: номер, название и статус.
- `status_summary_<дата-время>.csv` — содержит сводную информацию о количестве PEP с каждым статусом и общее количество документов.

## Технологии

- Python
- Scrapy
- CSV

## Автор

**Шишлов Кирилл Александрович**

GitHub: [Kirullk](https://github.com/Kirullk)

Telegram: [@kiyrer](https://t.me/kiyrer)

Email: [kirill14659@gmail.com](mailto:kirill14659@gmail.com)