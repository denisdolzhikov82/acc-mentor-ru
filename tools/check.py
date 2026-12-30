"""Проверка совпадения заданий в тренажёре и в материалах наставника."""
import json
from collections import Counter
from pathlib import Path

from pages import render

root = Path(__file__).resolve().parents[1]
html = (root / "Тренажёр.html").read_text(encoding="utf-8")
rows, _ = json.JSONDecoder().raw_decode(html.split("const bank=", 1)[1])
bank = {r["id"]: r for r in rows}
letters = "АБВГ"
seen = set()
assert len(rows) == len(bank) == len({r["q"] for r in rows}) == 300
for file in sorted((root / "04_Задания").glob("*_Вопросы.json")):
    questions = json.loads(file.read_text(encoding="utf-8"))
    keyfile = file.with_name(file.name.replace("_Вопросы", "_Ключ"))
    keys = json.loads(keyfile.read_text(encoding="utf-8"))
    assert len(questions) == len(keys), file.name
    for question in questions:
        uid = question["id"]
        assert uid not in seen, uid
        seen.add(uid)
        entry, key = bank[uid], keys[uid]
        assert entry["q"] == question["question"], uid
        assert len(entry["o"]) == len(set(entry["o"])) == 4, uid
        assert dict(zip(letters, entry["o"])) == question["options"], uid
        assert 0 <= entry["a"] < 4 and letters[entry["a"]] == key["correct"], uid
        assert entry["why"] and entry["why"] == key["why"], uid
        assert entry["src"] == key["source"] and entry["d"] == key["domain"], uid
    print(file.name, len(keys))
assert seen == set(bank)
for section in ("A", "B", "C"):
    counts = Counter(r["d"] for r in rows if r["mode"] == section)
    assert counts == {"eth": 9, "bnd": 9, "cmp": 12}, section
print("Совпали все 300 вопросов, ключи и пояснения.")

assert (root / "docs/index.html").read_text(encoding="utf-8") == render(), (
    "Обнови GitHub Pages командой python3 tools/pages.py"
)
