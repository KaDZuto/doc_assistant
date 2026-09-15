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
