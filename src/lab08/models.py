"""Модель Student как запись-словарь. Ровно 6 функций из задания A."""

from datetime import date


STUDENT_FIELDS = ("fio", "birthdate", "group", "gpa")


def make_student(fio, birthdate, group, gpa):
    """Конструктор: собирает запись, проверяя каждое поле."""
    # fio: строка, после strip() непустая
    if not isinstance(fio, str):
        raise ValueError("fio: must be a string")
    if not fio.strip():
        raise ValueError("fio: must not be empty")

    # group: строка, после strip() непустая
    if not isinstance(group, str):
        raise ValueError("group: must be a string")
    if not group.strip():
        raise ValueError("group: must not be empty")

    # birthdate: строка YYYY-MM-DD, реальная дата, не в будущем
    if not isinstance(birthdate, str):
        raise ValueError("birthdate: must be a string in YYYY-MM-DD format")
    if len(birthdate) != 10 or birthdate[4] != "-" or birthdate[7] != "-":
        raise ValueError(
            f"birthdate: must match YYYY-MM-DD, got {birthdate!r}"
        )
    try:
        born = date.fromisoformat(birthdate)   # ловит 2003-02-30
    except ValueError as e:
        raise ValueError(
            f"birthdate: {birthdate!r} is not a real date ({e})"
        )
    if born > date.today():
        raise ValueError(f"birthdate: {birthdate} is in the future")

    # gpa: int или float (не bool), 0..5, приводим к float
    if isinstance(gpa, bool) or not isinstance(gpa, (int, float)):
        raise ValueError("gpa: must be int or float (bool is not allowed)")
    if not (0 <= gpa <= 5):
        raise ValueError(f"gpa: must be between 0 and 5, got {gpa}")

    return {
        "fio": fio.strip(),
        "birthdate": birthdate,
        "group": group.strip(),
        "gpa": float(gpa),
    }


def validate_student(rec):
    """Проверяет набор ключей и каждое значение. None или ValueError."""
    if not isinstance(rec, dict):
        raise ValueError(f"record: must be a dict, got {type(rec).__name__}")

    expected = set(STUDENT_FIELDS)
    actual = set(rec.keys())
    if actual != expected:
        missing = expected - actual
        extra = actual - expected
        parts = []
        if missing:
            parts.append(f"missing keys: {sorted(missing)}")
        if extra:
            parts.append(f"extra keys: {sorted(extra)}")
        raise ValueError("record: " + "; ".join(parts))

    # дальше — те же проверки, что в make_student, для каждого поля
    if not isinstance(rec["fio"], str) or not rec["fio"].strip():
        raise ValueError("fio: must be a non-empty string")

    if not isinstance(rec["group"], str) or not rec["group"].strip():
        raise ValueError("group: must be a non-empty string")

    bd = rec["birthdate"]
    if not isinstance(bd, str):
        raise ValueError("birthdate: must be a string in YYYY-MM-DD format")
    if len(bd) != 10 or bd[4] != "-" or bd[7] != "-":
        raise ValueError(
            f"birthdate: must match YYYY-MM-DD, got {bd!r}"
        )
    try:
        born = date.fromisoformat(bd)
    except ValueError as e:
        raise ValueError(f"birthdate: {bd!r} is not a real date ({e})")
    if born > date.today():
        raise ValueError(f"birthdate: {bd} is in the future")

    gpa = rec["gpa"]
    if isinstance(gpa, bool) or not isinstance(gpa, (int, float)):
        raise ValueError("gpa: must be int or float (bool is not allowed)")
    if not (0 <= gpa <= 5):
        raise ValueError(f"gpa: must be between 0 and 5, got {gpa}")


def student_age(rec, today=None):
    """Полных лет на дату today (по умолчанию date.today())."""
    born = date.fromisoformat(rec["birthdate"])
    if today is None:
        today = date.today()
    age = today.year - born.year
    # день рождения в этом году ещё не наступил?
    if (today.month, today.day) < (born.month, born.day):
        age -= 1
    return age


def format_student(rec):
    """Иванов И.И. (БИВТ-26-6-1), 19 лет, GPA 4.30"""
    validate_student(rec)

    parts = rec["fio"].split()
    if len(parts) >= 3:
        short = f"{parts[0]} {parts[1][0]}.{parts[2][0]}."
    elif len(parts) == 2:
        short = f"{parts[0]} {parts[1][0]}."
    else:
        short = rec["fio"]

    age = student_age(rec)

    # склонение: 1 год / 2 года / 5 лет
    n = age % 100
    if 11 <= n <= 19:
        word = "лет"
    elif n % 10 == 1:
        word = "год"
    elif 2 <= n % 10 <= 4:
        word = "года"
    else:
        word = "лет"

    return (
        f"{short} ({rec['group']}), "
        f"{age} {word}, "
        f"GPA {rec['gpa']:.2f}"
    )


def student_to_dict(rec):
    """Копия записи (новая, не та же самая) для сериализации."""
    validate_student(rec)
    return {key: rec[key] for key in STUDENT_FIELDS}


def student_from_dict(d):
    """Десериализация: ровно нужные ключи, gpa → float, валидация."""
    if not isinstance(d, dict):
        raise ValueError(f"record: must be a dict, got {type(d).__name__}")
    expected = set(STUDENT_FIELDS)
    actual = set(d.keys())
    if actual != expected:
        missing = expected - actual
        extra = actual - expected
        parts = []
        if missing:
            parts.append(f"missing keys: {sorted(missing)}")
        if extra:
            parts.append(f"extra keys: {sorted(extra)}")
        raise ValueError("record: " + "; ".join(parts))

    gpa = d["gpa"]
    if isinstance(gpa, bool):                  # ← проверяем ДО float()
        raise ValueError("gpa: bool is not allowed")
    if not isinstance(gpa, (int, float)):
        try:
            gpa = float(gpa)                   # "4.3" → 4.3
        except (TypeError, ValueError):
            raise ValueError(f"gpa: cannot convert {gpa!r} to float")

    return make_student(d["fio"], d["birthdate"], d["group"], gpa)