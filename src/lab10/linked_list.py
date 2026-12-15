"""Односвязный список: узел Node + функции ll_*.

Список задаётся ссылкой на голову (Node | None).
Все функции, которые могут сменить голову, возвращают новую голову,
поэтому вызывать их нужно как: head = ll_prepend(head, x).
"""


class Node:
    """Узел односвязного списка. Только конструктор, никаких методов."""

    def __init__(self, value, next=None):
        self.value = value
        self.next = next


# ------------------------------------------------------------- создание

def ll_from_list(values):
    """Собрать список из обычного list. ll_from_list([]) -> None."""
    head = None
    tail = None
    for v in values:
        node = Node(v)
        if head is None:
            head = node
            tail = node
        else:
            tail.next = node
            tail = node
    return head


def ll_to_list(head):
    """Значения от головы к хвосту в виде обычного list."""
    out = []
    cur = head
    while cur is not None:
        out.append(cur.value)
        cur = cur.next
    return out


def ll_length(head):
    """Количество узлов. O(n)."""
    n = 0
    cur = head
    while cur is not None:
        n += 1
        cur = cur.next
    return n


# ------------------------------------------------------------- изменение

def ll_prepend(head, value):
    """Добавить в начало за O(1). Возвращает новую голову."""
    return Node(value, head)


def ll_append(head, value):
    """Добавить в конец. O(n) проходом. Возвращает голову."""
    node = Node(value)
    if head is None:
        return node
    cur = head
    while cur.next is not None:
        cur = cur.next
    cur.next = node
    return head


def ll_insert(head, idx, value):
    """Вставить по индексу idx (допустимо 0 .. ll_length(head)).

    Индекс вне диапазона -> IndexError. Возвращает голову.
    """
    if idx < 0:
        raise IndexError(f"ll_insert: индекс {idx} вне диапазона")
    if idx == 0:
        return Node(value, head)

    prev = head
    for _ in range(idx - 1):
        if prev is None:
            raise IndexError(f"ll_insert: индекс {idx} вне диапазона")
        prev = prev.next
    if prev is None:
        raise IndexError(f"ll_insert: индекс {idx} вне диапазона")

    prev.next = Node(value, prev.next)
    return head


def ll_remove(head, value):
    """Удалить первое вхождение value. Нет такого -> ValueError.

    Возвращает новую голову (голова могла смениться).
    """
    if head is None:
        raise ValueError(f"ll_remove: значение {value!r} не найдено")
    if head.value == value:
        return head.next

    prev = head
    cur = head.next
    while cur is not None:
        if cur.value == value:
            prev.next = cur.next
            return head
        prev = cur
        cur = cur.next

    raise ValueError(f"ll_remove: значение {value!r} не найдено")


def ll_reverse(head):
    """Развернуть список итеративно тремя ссылками prev / cur / nxt. O(n)."""
    prev = None
    cur = head
    while cur is not None:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    return prev


# ------------------------------------------------------------- вывод

def ll_repr(head):
    """[1] -> [2] -> [3] -> None; для пустого списка — None."""
    if head is None:
        return "None"
    parts = []
    cur = head
    while cur is not None:
        parts.append(f"[{cur.value}]")
        cur = cur.next
    return " -> ".join(parts) + " -> None"


# ------------------------------------------------------------------- демо

if __name__ == "__main__":
    head = ll_from_list([1, 2, 3])
    print("исходный:  ", ll_repr(head))
    print("длина:     ", ll_length(head))

    head = ll_prepend(head, 0)
    head = ll_append(head, 4)
    print("после +0/4:", ll_repr(head))

    head = ll_insert(head, 3, 99)
    print("insert(3): ", ll_repr(head))

    head = ll_remove(head, 99)
    print("remove(99):", ll_repr(head))

    print("до reverse:", ll_repr(head))
    head = ll_reverse(head)
    print("после     :", ll_repr(head))

    print("ll_to_list:", ll_to_list(head))