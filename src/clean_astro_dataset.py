"""
Очистка датасета рефератов arXiv (astro-ph) для последующего обучения/
дообучения модели.

Источник данных (сырые данные): data/raw/astro-ph_abstracts_raw.tsv.xz
  - метаданные и рефераты статей категории astro-ph с arXiv
    (снимок метаданных на 2019-01-01, источник: staeiou/arxiv_archive)

Результат (очищенные данные): data/processed/astro_ph_abstracts_clean.jsonl.gz
  - по одной статье в строке (JSON lines), поле abstract_clean готово
    для токенизации / обучения языковой модели

Логика очистки соответствует ноутбуку notebooks/Очистка_датасета.ipynb:
  1. удаление пропусков
  2. приведение текста к нижнему регистру
  3. удаление знаков препинания
  4. удаление англоязычных стоп-слов
  5. удаление дублей по очищенному тексту реферата
"""

import string
from pathlib import Path

import pandas as pd
from nltk.corpus import stopwords

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "data" / "raw" / "astro-ph_abstracts_raw.tsv.xz"
DST = ROOT / "data" / "processed" / "astro_ph_abstracts_clean.jsonl.gz"

TEXT_COLUMN = "abstract"


def main() -> None:
    print("Загрузка датасета...")
    df = pd.read_csv(SRC, sep="\t", index_col=0, compression="xz", low_memory=False)
    print(f"Исходно строк: {len(df)}")

    # 1. Удаление пропусков
    df = df.dropna(subset=[TEXT_COLUMN, "title", "arxiv_id"])

    # 2. Приведение к нижнему регистру
    df[TEXT_COLUMN] = df[TEXT_COLUMN].astype(str).str.lower()

    # 3. Удаление пунктуации
    punctuation_table = str.maketrans("", "", string.punctuation)
    df[TEXT_COLUMN] = df[TEXT_COLUMN].str.translate(punctuation_table)

    # 4. Удаление стоп-слов (корпус на английском)
    stop_words = set(stopwords.words("english"))
    df[TEXT_COLUMN] = df[TEXT_COLUMN].apply(
        lambda x: " ".join(w for w in x.split() if w not in stop_words)
    )

    # 5. Удаление дублей по очищенному тексту
    df = df.drop_duplicates(subset=[TEXT_COLUMN], keep="first")
    df = df.reset_index(drop=True)

    print(f"Осталось строк после очистки: {len(df)}")

    out_cols = ["arxiv_id", "title", TEXT_COLUMN, "primary_cat", "categories", "created"]
    clean_df = df[out_cols].rename(columns={TEXT_COLUMN: "abstract_clean"})

    DST.parent.mkdir(parents=True, exist_ok=True)
    clean_df.to_json(
        DST,
        orient="records",
        lines=True,
        compression="gzip",
        force_ascii=False,
    )
    print(f"Сохранено: {DST}")


if __name__ == "__main__":
    main()
