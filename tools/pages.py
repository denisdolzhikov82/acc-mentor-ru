"""Сборка страницы тренажёра для GitHub Pages из автономного выпуска."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://denisdolzhikov82.github.io/acc-mentor-ru/"


def render():
    html = (ROOT / "Тренажёр.html").read_text(encoding="utf-8")
    description = (
        "Подготовка к экзамену ACC ICF на русском языке. "
        "Начните с 10 вопросов диагностики. Всего 300 заданий с разбором, "
        "пробная секция и репетиция на время. Бесплатно, без регистрации."
    )
    meta = f"""
<meta name="description" content="{description}">
<link rel="canonical" href="{SITE}">
<meta property="og:type" content="website">
<meta property="og:locale" content="ru_RU">
<meta property="og:title" content="ACC Mentor RU · Тренажёр для подготовки к экзамену ACC ICF">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{SITE}">
<meta property="og:image" content="{SITE}trainer.png">
<meta property="og:image:alt" content="Главный экран тренажёра ACC Mentor RU">
"""
    return html.replace("</title>", "</title>" + meta, 1)


if __name__ == "__main__":
    (ROOT / "docs/index.html").write_text(render(), encoding="utf-8")
