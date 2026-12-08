"""Стек (LIFO), очередь (FIFO) и проверка скобочной последовательности.

Стек хранится в обычном list (вершина — последний элемент),
очередь — в collections.deque (голова — левый край).
Никаких классов: только функции над контейнером.
"""

from collections import deque


# ---------------------------------------------------------------- стек (LIFO)

def stack_push(st, item):
    """Положить элемент на вершину стека. O(1)."""
    st.append(item)


def stack_pop(st):
    """Снять и вернуть верхний элемент. O(1).

    Пустой стек -> IndexError с понятным сообщением.
    """
    if not st:
        raise IndexError("stack_pop: стек пуст")
    return st.pop()


def stack_peek(st):
    """Вернуть верхний элемент без удаления. O(1).

    Пустой стек -> None (это описано в README).
    """
    if not st:
        return None
    return st[-1]


def stack_is_empty(st):
    """True, если стек пуст."""
    return len(st) == 0


# ------------------------------------------------------------- очередь (FIFO)

def queue_enqueue(q, item):
    """Добавить элемент в конец очереди. O(1)."""
    q.append(item)


def queue_dequeue(q):
    """Взять элемент из начала очереди. O(1) для deque.

    Пустая очередь -> IndexError с понятным сообщением.
    """
    if not q:
        raise IndexError("queue_dequeue: очередь пуста")
    return q.popleft()


def queue_peek(q):
    """Вернуть первый элемент без удаления. O(1).

    Пустая очередь -> None.
    """
    if not q:
        return None
    return q[0]


def queue_is_empty(q):
    """True, если очередь пуста."""
    return len(q) == 0


# ------------------------------------------------- задача на стек: скобки

_CLOSERS = {")": "(", "]": "[", "}": "{"}
_OPENERS = set(_CLOSERS.values())


def is_balanced(s):
    """Правильная ли скобочная последовательность для (), [], {}.

    Остальные символы игнорируются. Один проход, стек.
    """
    st = []
    for ch in s:
        if ch in _OPENERS:
            stack_push(st, ch)
        elif ch in _CLOSERS:
            if stack_is_empty(st):
                return False
            if stack_pop(st) != _CLOSERS[ch]:
                return False
    return stack_is_empty(st)


# ------------------------------------------------------------------- демо

if __name__ == "__main__":
    st = []
    for x in (1, 2, 3):
        stack_push(st, x)
    print("стек:", st, "peek =", stack_peek(st))
    print("pop  ->", stack_pop(st), "| pop ->", stack_pop(st))
    print("empty:", stack_is_empty(st))

    q = deque()
    for x in ("a", "b", "c"):
        queue_enqueue(q, x)
    print("очередь:", q, "peek =", queue_peek(q))
    print("dequeue ->", queue_dequeue(q))

    for expr in ("([]{})", "([)]", "((", "", "a(b[c]{d})e"):
        print(f"is_balanced({expr!r}) = {is_balanced(expr)}")