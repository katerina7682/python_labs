"""Функции хранилища и CRUD над студентами.

Все функции принимают путь к CSV-файлу первым аргументом.
Схема работы изменяющих операций: загрузить → изменить → сохранить.
"""

import csv
from pathlib import Path

from src.lab08.models import (
    STUDENT_FIELDS,
    student_from_dict,
    validate_student,
)

HEADER = list(STUDENT_FIELDS)

# ---------------------------------------------------------------------------
# Служебные функции хранилища
# ---------------------------------------------------------------------------

def ensure_storage(path):
    """Создать CSV-файл с заголовком, если его ещё нет."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        path.write_text(",".join(HEADER) + "\n", encoding="utf-8")


def load_students(path):
    """Прочитать все записи из CSV.

    Возвращает list[dict] с gpa: float (после student_from_dict).
    При неверном заголовке — ValueError.
    """
    path = Path(path)
    ensure_storage(path)

    with path.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)

        if reader.fieldnames != HEADER:
            raise ValueError(
                f"Неверный заголовок CSV: ожидается {HEADER}, "
                f"получено {reader.fieldnames}"
            )

        students = []
        for row in reader:
            if None in row:
                raise ValueError(f"Лишние колонки в строке: {row}")
            students.append(student_from_dict(row))
        return students


def save_students(path, students):
    """Перезаписать файл целиком через DictWriter."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=HEADER)
        writer.writeheader()
        for s in students:
            writer.writerow({k: s[k] for k in HEADER})
