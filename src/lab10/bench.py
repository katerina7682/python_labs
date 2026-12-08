"""Бенчмарки ЛР10: очередь list vs deque, вставка в начало list vs ll_prepend.

Печатает таблицу в консоль и пишет data/lab10/bench.csv.
"""

import csv
import os
import timeit
from collections import deque

from src.lab10.linked_list import ll_prepend


# ------------------------------------------------------------ запись CSV

def _write_csv(path, header, rows):
    """Аналог write_csv из ЛР4 (чтобы bench.py не зависел от lab04)."""
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)


# ------------------------------------------------------------ бенчмарки

def bench_queue(n):
    """n раз list.pop(0) против n раз deque.popleft()."""
    lst = list(range(n))
    dq = deque(range(n))

    t_list = timeit.timeit(lambda: lst.pop(0), number=n)
    t_deque = timeit.timeit(lambda: dq.popleft(), number=n)
    return t_list, t_deque


def bench_prepend(n):
    """n раз list.insert(0, 0) против n раз ll_prepend(head, 0)."""
    lst = []
    state = [None]  # голова связного списка

    def prepend_once():
        state[0] = ll_prepend(state[0], 0)

    t_list = timeit.timeit(lambda: lst.insert(0, 0), number=n)
    t_ll = timeit.timeit(prepend_once, number=n)
    return t_list, t_ll


# ------------------------------------------------------------ вывод

_HEADER = f"{'операция':<36}{'n':>8}{'list, с':>12}{'deque/ll, с':>14}{'list / др.':>12}"


def _fmt(op, n, t_list, t_other):
    ratio = t_list / t_other if t_other else float("inf")
    return f"{op:<36}{n:>8}{t_list:>12.4f}{t_other:>14.4f}{ratio:>11.1f}x"


def main():
    sizes = (10_000, 100_000)
    rows = []

    print(_HEADER)
    print("-" * len(_HEADER))

    for n in sizes:
        t_list, t_deque = bench_queue(n)
        print(_fmt("queue: pop(0) vs popleft()", n, t_list, t_deque))
        rows.append(["queue pop(0) vs popleft()", n, f"{t_list:.6f}",
                     f"{t_deque:.6f}", f"{t_list / t_deque:.3f}"])

        t_list2, t_ll = bench_prepend(n)
        print(_fmt("prepend: insert(0) vs ll_prepend", n, t_list2, t_ll))
        rows.append(["list.insert(0) vs ll_prepend", n, f"{t_list2:.6f}",
                     f"{t_ll:.6f}", f"{t_list2 / t_ll:.3f}"])

    out_path = os.path.join(
        os.path.dirname(__file__), "..", "..", "data", "lab10", "bench.csv"
    )
    out_path = os.path.normpath(out_path)
    _write_csv(
        out_path,
        ["operation", "n", "list_sec", "deque_or_ll_sec", "list_ratio"],
        rows,
    )
    print(f"\nCSV сохранён: {out_path}")


if __name__ == "__main__":
    main()