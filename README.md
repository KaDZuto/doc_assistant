# Doc-Asistant

Проект doc-asistant. 
Чертков Александр МП303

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
# doc_assistant
