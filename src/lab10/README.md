<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="UTF-8">
<title>ЛР10 — Структуры данных: Stack, Queue, Linked List</title>
<style>
  body { font-family: -apple-system, Segoe UI, Roboto, sans-serif; max-width: 900px;
         margin: 2rem auto; padding: 0 1rem; line-height: 1.6; color: #222; }
  h1, h2, h3 { color: #1a3d6d; }
  code, pre { background: #f4f6f8; border-radius: 4px; }
  code { padding: 2px 5px; font-size: 0.95em; }
  pre { padding: 12px 16px; overflow-x: auto; }
  pre code { padding: 0; }
  table { border-collapse: collapse; margin: 1rem 0; width: 100%; }
  th, td { border: 1px solid #ccc; padding: 6px 10px; text-align: left; }
  th { background: #eef2f7; }
  .note { background: #fff8e1; border-left: 4px solid #f0b400; padding: 10px 14px; margin: 1rem 0; }
  .tree { font-family: monospace; white-space: pre; background: #f4f6f8; padding: 12px; border-radius: 6px; }
</style>
</head>
<body>

<h1>ЛР10 — Структуры данных: Stack, Queue, Linked List и бенчмарки</h1>

<p><strong>Цель:</strong> реализовать базовые структуры данных (стек, очередь, связный список)
без классов, сравнить их производительность и научиться думать в терминах асимптотики
(<code>O(1)</code>, <code>O(n)</code>).</p>

<p>Единственное исключение — узел списка <code>Node</code>: это запись из двух полей, а не ООП.</p>

<h2>1. Теоретическая часть</h2>

<h3>1.1. Стек (LIFO)</h3>
<p>Стек — структура данных, работающая по принципу <em>Last In — First Out</em>
(«последним пришёл — первым вышел»). Реализуется поверх обычного <code>list</code>:
вершина стека — последний элемент <code>st[-1]</code>.</p>
<ul>
  <li><code>push</code> — <code>st.append(x)</code> → <strong>O(1)</strong></li>
  <li><code>pop</code> — <code>st.pop()</code> → <strong>O(1)</strong></li>
  <li><code>peek</code> — <code>st[-1]</code> → <strong>O(1)</strong></li>
  <li><code>is_empty</code> — <code>len(st) == 0</code> → <strong>O(1)</strong></li>
</ul>

<h3>1.2. Очередь (FIFO)</h3>
<p>Очередь — структура данных <em>First In — First Out</em>. Классическая ошибка —
реализовать её через <code>list.pop(0)</code>: этот вызов сдвигает все оставшиеся элементы,
давая <strong>O(n)</strong>. Правильный выбор — <code>collections.deque</code>,
где <code>popleft()</code> и <code>append()</code> работают за <strong>O(1)</strong>.</p>
<ul>
  <li><code>enqueue</code> — <code>q.append(x)</code> → <strong>O(1)</strong></li>
  <li><code>dequeue</code> — <code>q.popleft()</code> → <strong>O(1)</strong></li>
  <li><code>peek</code> — <code>q[0]</code> → <strong>O(1)</strong></li>
  <li><code>is_empty</code> — <code>len(q) == 0</code> → <strong>O(1)</strong></li>
</ul>

<h3>1.3. Односвязный список</h3>
<p>Список состоит из узлов <code>Node(value, next)</code>, лежащих в памяти в произвольных
местах и связанных ссылками. Список задаётся ссылкой на голову
(<code>head</code>) или <code>None</code>, если он пуст.</p>
<ul>
  <li><code>prepend</code> — O(1)</li>
  <li><code>append</code> — O(n) (нужно дойти до хвоста)</li>
  <li><code>insert(i)</code> — O(n)</li>
  <li><code>remove(value / at i)</code> — O(n)</li>
  <li><code>reverse</code> — O(n), итеративно, без копирования значений</li>
  <li>доступ по индексу — O(n)</li>
</ul>

<div class="note">
<strong>Правило «голова может смениться».</strong>
Функции, способные изменить первый узел, <strong>возвращают новую голову</strong>.
Их нужно вызывать как <code>head = ll_prepend(head, x)</code>.
Это то же правило «имя → объект», что и в Л1/Л3.
</div>

<h2>2. Реализованные функции</h2>

<h3>2.1. <code>src/lab10/structures.py</code></h3>

<table>
  <tr><th>Функция</th><th>Назначение</th><th>Сложность</th></tr>
  <tr><td><code>stack_push(st, item)</code></td><td>положить на вершину стека</td><td>O(1)</td></tr>
  <tr><td><code>stack_pop(st)</code></td><td>снять верхний элемент; пусто → <code>IndexError</code></td><td>O(1)</td></tr>
  <tr><td><code>stack_peek(st)</code></td><td>посмотреть верхний; пусто → <code>None</code></td><td>O(1)</td></tr>
  <tr><td><code>stack_is_empty(st)</code></td><td>проверка на пустоту</td><td>O(1)</td></tr>
  <tr><td><code>queue_enqueue(q, item)</code></td><td>добавить в конец очереди</td><td>O(1)</td></tr>
  <tr><td><code>queue_dequeue(q)</code></td><td>взять из начала; пусто → <code>IndexError</code></td><td>O(1)</td></tr>
  <tr><td><code>queue_peek(q)</code></td><td>посмотреть первый; пусто → <code>None</code></td><td>O(1)</td></tr>
  <tr><td><code>queue_is_empty(q)</code></td><td>проверка на пустоту</td><td>O(1)</td></tr>
  <tr><td><code>is_balanced(s)</code></td><td>проверка скобочной последовательности <code>()[]{}</code></td><td>O(n)</td></tr>
</table>

<p><strong>Пример:</strong></p>
<pre><code>from src.lab10.structures import stack_push, stack_pop, stack_peek, stack_is_empty
from src.lab10.structures import queue_enqueue, queue_dequeue, queue_peek, queue_is_empty
from src.lab10.structures import is_balanced
from collections import deque

st = []
stack_push(st, 1); stack_push(st, 2); stack_push(st, 3)
stack_peek(st)          # 3
stack_pop(st)           # 3
stack_is_empty(st)      # False

q = deque()
queue_enqueue(q, "a"); queue_enqueue(q, "b"); queue_enqueue(q, "c")
queue_peek(q)           # "a"
queue_dequeue(q)        # "a"
queue_is_empty(q)       # False

is_balanced("([]{})")   # True
is_balanced("([)]")     # False
is_balanced("((")       # False
is_balanced("")         # True</code></pre>

<h3>2.2. <code>src/lab10/linked_list.py</code></h3>

<table>
  <tr><th>Функция</th><th>Назначение</th><th>Сложность</th></tr>
  <tr><td><code>Node(value, next=None)</code></td><td>узел списка (только <code>__init__</code>)</td><td>—</td></tr>
  <tr><td><code>ll_from_list(values)</code></td><td>построить список из <code>list</code></td><td>O(n)</td></tr>
  <tr><td><code>ll_to_list(head)</code></td><td>превратить обратно в <code>list</code></td><td>O(n)</td></tr>
  <tr><td><code>ll_length(head)</code></td><td>длина списка</td><td>O(n)</td></tr>
  <tr><td><code>ll_prepend(head, value)</code></td><td>вставить в начало</td><td>O(1)</td></tr>
  <tr><td><code>ll_append(head, value)</code></td><td>вставить в конец</td><td>O(n)</td></tr>
  <tr><td><code>ll_insert(head, idx, value)</code></td><td>вставить по индексу; вне <code>[0, len]</code> → <code>IndexError</code></td><td>O(n)</td></tr>
  <tr><td><code>ll_remove(head, value)</code></td><td>удалить первое вхождение; нет → <code>ValueError</code></td><td>O(n)</td></tr>
  <tr><td><code>ll_reverse(head)</code></td><td>развернуть на месте (prev/cur/nxt)</td><td>O(n)</td></tr>
  <tr><td><code>ll_repr(head)</code></td><td>строка <code>[1] -&gt; [2] -&gt; ... -&gt; None</code></td><td>O(n)</td></tr>
</table>

<p><strong>Пример:</strong></p>
<pre><code>from src.lab10.linked_list import (
    ll_from_list, ll_to_list, ll_length, ll_prepend, ll_append,
    ll_insert, ll_remove, ll_reverse, ll_repr
)

head = ll_from_list([1, 2, 3])
print(ll_repr(head))      # [1] -> [2] -> [3] -> None
print(ll_length(head))    # 3

head = ll_prepend(head, 0)
head = ll_append(head, 4)
head = ll_insert(head, 2, 99)
print(ll_repr(head))      # [0] -> [1] -> [99] -> [2] -> [3] -> [4] -> None

head = ll_remove(head, 99)
print(ll_repr(head))      # [0] -> [1] -> [2] -> [3] -> [4] -> None

print("before:", ll_repr(head))
head = ll_reverse(head)
print("after :", ll_repr(head))   # [4] -> [3] -> [2] -> [1] -> [0] -> None</code></pre>

<p>Скриншот <code>python -m</code> до и после <code>ll_reverse</code> — в
<code>images/lab10/</code>.</p>

<h2>3. Бенчмарки (<code>src/lab10/bench.py</code>)</h2>

<p>Через <code>timeit</code> измеряется на <code>n = 10_000</code> и <code>n = 100_000</code>:</p>
<ul>
  <li>очередь: <code>n</code> раз <code>list.pop(0)</code> против <code>deque.popleft()</code>;</li>
  <li>вставка в начало: <code>n</code> раз <code>list.insert(0, x)</code> против
      <code>n</code> раз <code>head = ll_prepend(head, x)</code>.</li>
</ul>
<p>Результат печатается таблицей в консоль и сохраняется в
<code>data/lab10/bench.csv</code> (через <code>write_csv</code> из ЛР4).</p>

<h3>3.1. Ожидаемые результаты (порядок величин)</h3>

<table>
  <tr>
    <th>Операция</th><th>n</th><th>list</th><th>deque / ll</th><th>во сколько раз</th>
  </tr>
  <tr><td><code>pop(0)</code> vs <code>popleft()</code></td><td>10 000</td>
      <td>~15 мс</td><td>~0.6 мс</td><td>~25×</td></tr>
  <tr><td><code>pop(0)</code> vs <code>popleft()</code></td><td>100 000</td>
      <td>~1.5 с</td><td>~6 мс</td><td>~250×</td></tr>
  <tr><td><code>insert(0, x)</code> vs <code>ll_prepend</code></td><td>10 000</td>
      <td>~15 мс</td><td>~8 мс</td><td>~2×</td></tr>
  <tr><td><code>insert(0, x)</code> vs <code>ll_prepend</code></td><td>100 000</td>
      <td>~1.5 с</td><td>~80 мс</td><td>~18×</td></tr>
</table>

<p><em>Значения зависят от машины — точные цифры смотрите в
<code>data/lab10/bench.csv</code> и на скриншоте в <code>images/lab10/</code>.</em></p>

<h3>3.2. Почему <code>pop(0)</code> медленный</h3>
<p><code>list</code> в CPython — это непрерывный массив указателей. Удаление элемента из начала
требует <strong>сдвига всех оставшихся <code>n-1</code> элементов влево</strong> на одну позицию.
Один вызов — <code>O(n)</code>, а серия из <code>n</code> удалений даёт суммарно
<code>O(n²)</code>. Отсюда видно, что время растёт квадратично: при увеличении
<code>n</code> в 10 раз отношение ко времени <code>deque</code> подскакивает с ~25× до ~250×.
У <code>deque</code> <code>popleft()</code> не сдвигает память — он лишь сдвигает
«указатель головы» внутри блока, оставаясь <code>O(1)</code>.</p>

<h3>3.3. Почему <code>ll_prepend</code> не медленнее с ростом n</h3>
<p><code>ll_prepend</code> создаёт один новый узел и меняет одну ссылку
<code>new.next = head</code> — это <strong>O(1)</strong>, не зависящее от длины списка.
Суммарно <code>n</code> вставок дают <strong>O(n)</strong>. В отличие от
<code>list.insert(0, x)</code>, где каждая вставка сдвигает весь массив
(<code>O(n)</code>), у связного списка нет ни массива, ни сдвигов —
только переустановка ссылок. Поэтому время на <code>ll_prepend</code> растёт линейно,
а время <code>list.insert(0, x)</code> — квадратично, и разрыв увеличивается с ростом
<code>n</code>. Обратная сторона медали — доступ по индексу в связном списке
<code>O(n)</code>, что видно по <code>ll_append</code> и <code>ll_length</code>.</p>

<h2>4. Структура репозитория</h2>

<div class="tree">python_labs/
├─ README.md
├─ src/
│   ├─ lab08/
│   ├─ lab09/
│   └─ lab10/
│       ├─ __init__.py
│       ├─ structures.py      # стек и очередь + is_balanced
│       ├─ linked_list.py     # Node + функции ll_*
│       └─ bench.py           # timeit
├─ data/
│   └─ lab10/
│       └─ bench.csv
└─ images/
    └─ lab10/
        ├─ structures_usage.png
        ├─ linked_list_reverse.png
        └─ bench_table.png</div>

<h2>5. Скриншоты (<code>images/lab10/</code>)</h2>
<ol>
  <li>Примеры использования структур через <code>python -m</code>.</li>
  <li><code>ll_repr</code> до и после <code>ll_reverse</code>.</li>
  <li>Таблица результатов бенчмарка.</li>
</ol>

<h2>6. Что сдавать</h2>
<ul>
  <li><code>src/lab10/structures.py</code> — функции стека и очереди, <code>is_balanced</code>.</li>
  <li><code>src/lab10/linked_list.py</code> — <code>Node</code> и рабочие функции <code>ll_*</code>.</li>
  <li><code>src/lab10/bench.py</code> — бенчмарки.</li>
  <li>Общий <code>README.md</code> репозитория и <code>lab10/README.md</code> (этот файл).</li>
  <li><code>images/lab10/</code> — скриншоты.</li>
  <li><code>data/lab10/bench.csv</code> — данные бенчмарка.</li>
</ul>

</body>
</html>