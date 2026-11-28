"""Сериализация записей Student в JSON и обратно. Ровно 2 функции из задания B.

Политика обработки битых записей: STRICT.
Первая же невалидная запись → ValueError с номером записи и причиной.
"""

import json
from pathlib import Path

try:
    from .models import student_to_dict, student_from_dict
except ImportError:
    from models import student_to_dict, student_from_dict


def students_to_json(students, path):
    """Сохраняет список записей в JSON-массив (ensure_ascii=False, indent=2)."""
    data = [student_to_dict(s) for s in students]
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def students_from_json(path):
    """Читает JSON-массив, каждую запись прогоняет через student_from_dict.

    Политика STRICT: при первой же битой записи бросается ValueError
    с номером записи (с нуля) и причиной.
    """
    with open(path, "r", encoding="utf-8") as f:
        raw = json.load(f)

    if not isinstance(raw, list):
        raise ValueError(
            f"top-level JSON must be a list, got {type(raw).__name__}"
        )

    result = []
    for i, item in enumerate(raw):
        try:
            result.append(student_from_dict(item))
        except ValueError as e:
            raise ValueError(f"record #{i}: {e}") from e
    return result