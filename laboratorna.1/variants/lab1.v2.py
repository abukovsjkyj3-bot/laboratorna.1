import json, math, sys
from pathlib import Path
from input_helper import read_finite_float

if len(sys.argv) != 2 or not sys.argv[1].isdigit() or not 1 <= int(sys.argv[1]) <= 30:
    raise SystemExit("Запуск: python student_starter.py НОМЕР_1_30")

card = json.loads(Path(__file__).with_name("student_variants.json").read_text(encoding="utf-8"))["variants"][int(sys.argv[1]) - 1]
print("Варіант:", card["number"], card["title"])

values = {}
for spec in card["inputs"]:
    while True:
        val = read_finite_float(f"{spec['label']}, {spec['unit']}: ")
        if spec.get("strictly_positive") and val <= 0:
            print("Помилка: значення має бути більшим за 0")
            continue
        if "min" in spec and val < spec["min"]:
            print(f"Помилка: мінімальне значення {spec['min']}")
            continue
        if "max" in spec and val > spec["max"]:
            print(f"Помилка: максимальне значення {spec['max']}")
            continue
        values[spec["name"]] = val
        break

area = values["width"] * values["height"]
print(f"{card['result_name']}: {area:.{card['display_decimals']}f} {card['result_unit']}")

