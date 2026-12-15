"""CLI над group.py: add / list / find / remove / update.

Запуск: python -m src.lab09.cli_students list --sort gpa
"""

import argparse
import sys

from src.lab08.models import format_student
from src.lab09 import group

DEFAULT_DB = "data/lab09/students.csv"


# ---------------------------------------------------------------------------
# Подкоманды
# ---------------------------------------------------------------------------

def cmd_add(args):
    student = {
        "fio": args.fio,
        "birthdate": args.birthdate,
        "group": args.group,
        "gpa": args.gpa,
    }
    try:
        group.add_student(args.db, student)
    except (ValueError, KeyError) as e:
        print(f"Ошибка: {e}", file=sys.stderr)
        return 1
    print(f"Добавлен: {student['fio']}")
    return 0


def cmd_list(args):
    try:
        students = group.list_students(args.db, sort_by=args.sort)
    except ValueError as e:
        print(f"Ошибка: {e}", file=sys.stderr)
        return 1
    if not students:
        print("Список пуст")
        return 0
    for s in students:
        print(format_student(s))
    return 0


def cmd_find(args):
    students = group.find_students(args.db, args.q)
    if not students:
        print("Ничего не найдено")
        return 0
    for s in students:
        print(format_student(s))
    return 0


def cmd_remove(args):
    count = group.remove_student(args.db, args.fio)
    print(f"Удалено записей: {count}")
    return 0


def cmd_update(args):
    fields = {}
    if args.gpa is not None:
        fields["gpa"] = args.gpa
    if args.group is not None:
        fields["group"] = args.group
    if args.birthdate is not None:
        fields["birthdate"] = args.birthdate

    if not fields:
        print("Не указаны поля для обновления", file=sys.stderr)
        return 1

    try:
        ok = group.update_student(args.db, args.fio, **fields)
    except (ValueError, KeyError) as e:
        print(f"Ошибка: {e}", file=sys.stderr)
        return 1
    if not ok:
        print(f"Студент не найден: {args.fio}", file=sys.stderr)
        return 1
    print(f"Обновлён: {args.fio}")
    return 0


# ---------------------------------------------------------------------------
# Парсер
# ---------------------------------------------------------------------------

def build_parser():
    parser = argparse.ArgumentParser(
        prog="cli_students",
        description="CRUD над студентами в CSV",
    )
    parser.add_argument(
        "--db",
        default=DEFAULT_DB,
        help=f"путь к CSV-хранилищу (по умолчанию {DEFAULT_DB})",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    # add
    a = sub.add_parser("add", help="добавить студента")
    a.add_argument("--fio", required=True)
    a.add_argument("--birthdate", required=True)
    a.add_argument("--group", required=True)
    a.add_argument("--gpa", required=True, type=float)
    a.set_defaults(func=cmd_add)

    # list
    l = sub.add_parser("list", help="вывести всех студентов")
    l.add_argument("--sort", choices=["fio", "gpa"], default=None)
    l.set_defaults(func=cmd_list)

    # find
    f = sub.add_parser("find", help="найти по подстроке в ФИО")
    f.add_argument("--q", required=True)
    f.set_defaults(func=cmd_find)

    # remove
    r = sub.add_parser("remove", help="удалить по ФИО")
    r.add_argument("--fio", required=True)
    r.set_defaults(func=cmd_remove)

    # update
    u = sub.add_parser("update", help="обновить запись по ФИО")
    u.add_argument("--fio", required=True)
    u.add_argument("--gpa", type=float, default=None)
    u.add_argument("--group", default=None)
    u.add_argument("--birthdate", default=None)
    u.set_defaults(func=cmd_update)

    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())