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


# ---------------------------------------------------------------------------
# CRUD
# ---------------------------------------------------------------------------

def _check_valid(student):
    try:
        ok = validate_student(student)
    except Exception:
        ok = False
    if not ok:
        raise ValueError(f"Некорректная запись студента: {student}")


def add_student(path, student):
    """Добавить студента в конец CSV (с валидацией)."""
    _check_valid(student)
    students = load_students(path)
    students.append(student)
    save_students(path, students)


def list_students(path, sort_by=None):
    """Все студенты. sort_by ∈ {None, 'fio', 'gpa'}."""
    students = load_students(path)
    if sort_by is None:
        return students
    if sort_by not in ("fio", "gpa"):
        raise ValueError(f"Неизвестное поле сортировки: {sort_by!r}")
    return sorted(students, key=lambda s: s[sort_by])


def find_students(path, substr):
    """Поиск по подстроке в ФИО без учёта регистра."""
    needle = substr.lower()
    return [s for s in load_students(path) if needle in s["fio"].lower()]


def remove_student(path, fio):
    """Удалить все записи с указанным ФИО. Вернуть количество удалённых."""
    students = load_students(path)
    remaining = [s for s in students if s["fio"] != fio]
    removed = len(students) - len(remaining)
    if removed:
        save_students(path, remaining)
    return removed


def update_student(path, fio, **fields):
    """Обновить поля первой записи с данным ФИО.

    Неизвестный ключ — KeyError. Результат валидируется.
    True — если запись найдена и обновлена, иначе False.
    """
    for key in fields:
        if key not in HEADER:
            raise KeyError(f"Неизвестное поле: {key!r}")

    students = load_students(path)
    for s in students:
        if s["fio"] == fio:
            updated = {**s, **fields}
            _check_valid(updated)
            s.update(fields)
            save_students(path, students)
            return True
    return False