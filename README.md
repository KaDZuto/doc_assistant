# Doc-Asistant

Проект doc-asistant.

## Структура проекта

```
doc-asistant/
├── venv/                  # виртуальное окружение (не коммитится)
├── data/
│   ├── raw/               # исходные (сырые) данные
│   └── processed/         # обработанные данные
├── src/                   # исходный код
│   └── __init__.py
├── notebooks/             # jupyter-ноутбуки
├── models/                # обученные модели
├── tests/                 # тесты
├── requirements.txt       # зависимости проекта
├── .gitignore
└── README.md
```

## Установка

```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Датасет: рефераты arXiv astro-ph

Для обучения/дообучения модели используется корпус рефератов статей
категории **astro-ph** с arXiv (снимок метаданных на 2019-01-01,
источник: [staeiou/arxiv_archive](https://github.com/staeiou/arxiv_archive)).

| | Файл | Строк | Описание |
|---|---|---|---|
| Сырые данные | `data/raw/astro-ph_abstracts_raw.tsv.xz` | 248 497 | Исходные метаданные и рефераты без обработки |
| Обработанные данные | `data/processed/astro_ph_abstracts_clean.jsonl.gz` | 248 356 | Очищенный текст, готов к обучению/дообучению модели |

Очистка (`src/clean_astro_dataset.py`, логика из `notebooks/Очистка_датасета.ipynb`):
1. удаление пропусков;
2. приведение текста реферата к нижнему регистру;
3. удаление знаков препинания;
4. удаление англоязычных стоп-слов;
5. удаление дублей по очищенному тексту реферата.

Запуск очистки:

```
python src/clean_astro_dataset.py
```

Обе папки (`data/raw/`, `data/processed/`) исключены из git через
`.gitignore` — версионировать их нужно через DVC (см. ниже), а не
коммитить в репозиторий напрямую.

## Версионирование данных (DVC)

```
pip install dvc[s3]
dvc init
```

## Git

```
git init
git add .
git commit -m "Initial commit"
git push
```
