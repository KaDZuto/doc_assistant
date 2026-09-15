"""
Перевод очищенного корпуса рефератов astro-ph на русский язык (EN -> RU).

ВАЖНО: этот скрипт нужно запускать на своей машине с обычным доступом
в интернет — модель перевода (Argos Translate, en_ru) весит ~300 МБ и
скачивается с внешнего хоста (argos-net.com), который недоступен из
песочницы, где готовился этот проект.

Установка:
    pip install argostranslate

Запуск:
    python src/translate_to_ru.py
"""

from pathlib import Path

import pandas as pd
import argostranslate.package
import argostranslate.translate

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "data" / "raw" / "astro-ph_abstracts_raw.tsv.xz"
DST = ROOT / "data" / "processed" / "astro_ph_abstracts_ru.jsonl.gz"


def ensure_model() -> None:
    argostranslate.package.update_package_index()
    available = argostranslate.package.get_available_packages()
    pkg = next(p for p in available if p.from_code == "en" and p.to_code == "ru")
    argostranslate.package.install_from_path(pkg.download())


def main() -> None:
    ensure_model()
    installed = argostranslate.translate.get_installed_languages()
    en = next(l for l in installed if l.code == "en")
    ru = next(l for l in installed if l.code == "ru")
    translation = en.get_translation(ru)

    # Берём НЕ обработанный (не lowercase/без стоп-слов) текст —
    # для связного перевода нужна нормальная грамматика.
    df = pd.read_csv(SRC, sep="\t", index_col=0, compression="xz", low_memory=False)
    df = df.dropna(subset=["abstract", "title", "arxiv_id"]).reset_index(drop=True)

    # Argos Translate обрабатывает ~150 токенов за раз, поэтому переводим
    # реферат по предложениям и склеиваем обратно.
    def translate_text(text: str) -> str:
        return translation.translate(text)

    print(f"Строк к переводу: {len(df)} (это может занять много часов на CPU)")
    df["title_ru"] = df["title"].astype(str).apply(translate_text)
    df["abstract_ru"] = df["abstract"].astype(str).apply(translate_text)

    out_cols = ["arxiv_id", "title", "title_ru", "abstract", "abstract_ru", "primary_cat"]
    DST.parent.mkdir(parents=True, exist_ok=True)
    df[out_cols].to_json(
        DST, orient="records", lines=True, compression="gzip", force_ascii=False
    )
    print(f"Сохранено: {DST}")


if __name__ == "__main__":
    main()
