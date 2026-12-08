<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ЛР9 — CRUD над студентами в CSV</title>
<style>
  :root {
    --bg: #ffffff;
    --fg: #1f2328;
    --muted: #57606a;
    --border: #d0d7de;
    --code-bg: #f6f8fa;
    --accent: #0969da;
    --warn-bg: #fff8c5;
    --warn-border: #d4a72c;
    --ok-bg: #dafbe1;
    --ok-border: #2da44e;
    --err-bg: #ffebe9;
    --err-border: #cf222e;
  }
  body {
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto,
                 "Helvetica Neue", Arial, sans-serif;
    max-width: 960px;
    margin: 2rem auto;
    padding: 0 1rem;
    line-height: 1.6;
    color: var(--fg);
    background: var(--bg);
  }
  h1, h2, h3 { line-height: 1.25; margin-top: 2rem; }
  h1 { border-bottom: 2px solid var(--border); padding-bottom: .4rem; }
  h2 { border-bottom: 1px solid var(--border); padding-bottom: .3rem; }
  code {
    background: var(--code-bg);
    padding: .15em .35em;
    border-radius: 4px;
    font-family: "SFMono-Regular", Consolas, "Liberation Mono", Menlo, monospace;
    font-size: .92em;
  }
  pre {
    background: var(--code-bg);
    border: 1px solid var(--border);
    border-radius: 6px;
    padding: 1rem;
    overflow-x: auto;
    line-height: 1.45;
  }
  pre code { background: none; padding: 0; font-size: .9em; }
  table {
    border-collapse: collapse;
    width: 100%;
    margin: 1rem 0;
    font-size: .95em;
  }
  th, td {
    border: 1px solid var(--border);
    padding: .5rem .75rem;
    text-align: left;
    vertical-align: top;
  }
  th { background: var(--code-bg); font-weight: 600; }
  tr:nth-child(even) td { background: #fafbfc; }
  blockquote {
    border-left: 4px solid var(--accent);
    margin: 1rem 0;
    padding: .25rem 1rem;
    color: var(--muted);
    background: #f6f8fa;
    border-radius: 0 6px 6px 0;
  }
  ul, ol { padding-left: 1.5rem; }
  a { color: var(--accent); text-decoration: none; }
  a:hover { text-decoration: underline; }
  .callout {
    border: 1px solid var(--border);
    border-left-width: 4px;
    border-radius: 6px;
    padding: .75rem 1rem;
    margin: 1rem 0;
  }
  .callout.warn { background: var(--warn-bg); border-color: var(--warn-border); }
  .callout.ok   { background: var(--ok-bg);   border-color: var(--ok-border); }
  .callout.err  { background: var(--err-bg);  border-color: var(--err-border); }
  .callout::before {
    font-weight: 700;
    margin-right: .4em;
  }
  .callout.warn::before { content: "⚠️"; }
  .callout.ok::before   { content: "✅"; }
  .callout.err::before  { content: "❌"; }
  .toc {
    border: 1px solid var(--border);
    border-radius: 6px;
    padding: 1rem 1.25rem;
    background: #fafbfc;
  }
  .toc h2 { margin-top: 0; border: none; }
  .toc ol { margin: 0; }
  footer {
    margin-top: 3rem;
    padding-top: 1rem;
    border-top: 1px solid var(--border);
    color: var(--muted);
    font-size: .9em;
  }
</style>
</head>
<body>

<h1>Лабораторная работа №9 — CRUD над студентами в CSV</h1>

<nav class="toc">
  <h2>Содержание</h2>
  <ol>
    <li><a href="#about">О чём эта работа</a></li>
    <li><a href="#structure">Структура</a></li>
    <li><a href="#csv">Формат CSV</a></li>
    <li><a href="#usage">Запуск</a></li>
    <li><a href="#group">Модуль <code>group.py</code></a></li>
    <li><a href="#cli">CLI <code>cli_students.py</code></a></li>
    <li><a href="#validation">Валидация</a></li>
    <li><a href="#demo">Сценарий демонстрации</a></li>
    <li><a href="#screens">Скриншоты</a></li>
    <li><a href="#deliver">Что сдаётся</a></li>
    <li><a href="#limits">Известные ограничения</a></li>
    <li><a href="#lab08">Связь с ЛР8</a></li>
  </ol>
</nav>

<h2 id="about">1. О чём эта работа</h2>

<p>
Реализация набора CRUD-операций (Create / Read / Update / Delete) над
«базой данных» студентов, хранящейся в CSV-файле, плюс консольная утилита
с подкомандами <code>add</code>, <code>list</code>, <code>find</code>,
<code>remove</code>, <code>update</code>.
</p>

<p>Все операции работают по одной и той же схеме:</p>

<blockquote>
<strong>загрузить файл → изменить список в памяти → сохранить файл целиком</strong>
</blockquote>

<p>
CSV не умеет менять одну строку «на месте», поэтому любая изменяющая
операция перезаписывает файл полностью — это и есть основной паттерн лабы.
</p>

<h2 id="structure">2. Структура</h2>

<pre><code>python_labs/
├─ README.md
├─ src/
│  ├─ lab08/
│  │  └─ models.py              # Student, STUDENT_FIELDS, student_from_dict,
│  │                            # validate_student, format_student (из ЛР8)
│  └─ lab09/
│     ├─ __init__.py
│     ├─ group.py               # функции хранилища + CRUD
│     └─ cli_students.py        # CLI на argparse
├─ data/
│  └─ lab09/
│     └─ students.csv           # «база данных» студентов
└─ images/
   └─ lab09/                    # скриншоты работы</code></pre>

<h2 id="csv">3. Формат CSV</h2>

<p>
Файл <code>data/lab09/students.csv</code>, кодировка UTF-8, разделитель —
запятая.
</p>

<pre><code>fio,birthdate,group,gpa
Иванов Иван,2007-10-10,БИВТ-26-6-1,4.3
Петрова Анна,2007-03-15,БИВТ-26-6-1,4.8
Сидоров Олег,2006-12-01,БИВТ-26-6-2,3.9</code></pre>

<table>
  <thead>
    <tr>
      <th>Колонка</th>
      <th>Тип в CSV</th>
      <th>Тип в Python</th>
      <th>Примечание</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>fio</code></td>
      <td>строка</td>
      <td><code>str</code></td>
      <td>ФИО, используется как ключ поиска</td>
    </tr>
    <tr>
      <td><code>birthdate</code></td>
      <td>строка</td>
      <td><code>str</code></td>
      <td><code>YYYY-MM-DD</code></td>
    </tr>
    <tr>
      <td><code>group</code></td>
      <td>строка</td>
      <td><code>str</code></td>
      <td>название группы</td>
    </tr>
    <tr>
      <td><code>gpa</code></td>
      <td>строка</td>
      <td><code>float</code></td>
      <td>при чтении приводится к <code>float</code></td>
    </tr>
  </tbody>
</table>

<div class="callout warn">
  <strong>Главная ловушка лабы:</strong> из CSV <em>всё</em> приходит строками.
  Сравнение <code>"4.3" &gt; "10.0"</code> даст не то, что вы ожидаете, поэтому
  <code>student_from_dict</code> из ЛР8 обязательно приводит <code>gpa</code>
  к <code>float</code>.
</div>

<h2 id="usage">4. Запуск</h2>

<p>Все команды выполняются из корня репозитория.</p>

<pre><code># справка
python -m src.lab09.cli_students --help
python -m src.lab09.cli_students add --help

# список
python -m src.lab09.cli_students list
python -m src.lab09.cli_students list --sort fio
python -m src.lab09.cli_students list --sort gpa

# добавление
python -m src.lab09.cli_students add \
    --fio "Кузнецов Пётр" \
    --birthdate 2007-05-20 \
    --group "БИВТ-26-6-2" \
    --gpa 4.5

# поиск по подстроке в ФИО (без учёта регистра)
python -m src.lab09.cli_students find --q "Иван"

# обновление (можно указать любое подмножество полей)
python -m src.lab09.cli_students update --fio "Иванов Иван" --gpa 4.9
python -m src.lab09.cli_students update --fio "Иванов Иван" --group "БИВТ-26-6-2"

# удаление
python -m src.lab09.cli_students remove --fio "Сидоров Олег"

# другой файл-хранилище
python -m src.lab09.cli_students --db other.csv list</code></pre>

<h3>Коды возврата</h3>

<table>
  <thead>
    <tr><th>Код</th><th>Значение</th></tr>
  </thead>
  <tbody>
    <tr>
      <td><code>0</code></td>
      <td>успех (в том числе «список пуст», «ничего не найдено», «удалено 0»)</td>
    </tr>
    <tr>
      <td><code>1</code></td>
      <td>ошибка валидации, запись не найдена, не указаны поля для обновления</td>
    </tr>
    <tr>
      <td><code>2</code></td>
      <td>ошибка разбора аргументов (стандартное поведение <code>argparse</code>)</td>
    </tr>
  </tbody>
</table>

<p>
Ошибки печатаются в <strong>stderr</strong>, полезный вывод — в
<strong>stdout</strong>.
</p>

<h2 id="group">5. Модуль <code>src/lab09/group.py</code></h2>

<h3>Служебные функции хранилища</h3>

<table>
  <thead>
    <tr><th>Функция</th><th>Назначение</th></tr>
  </thead>
  <tbody>
    <tr>
      <td><code>ensure_storage(path)</code></td>
      <td>создать файл с заголовком <code>fio,birthdate,group,gpa</code>,
          если его нет; создать недостающие каталоги</td>
    </tr>
    <tr>
      <td><code>load_students(path) -&gt; list[dict]</code></td>
      <td>прочитать все записи через <code>csv.DictReader</code>, каждую —
          через <code>student_from_dict</code>; неверный заголовок или лишние
          колонки → <code>ValueError</code></td>
    </tr>
    <tr>
      <td><code>save_students(path, students)</code></td>
      <td>перезаписать файл целиком через <code>csv.DictWriter</code>
          (<code>newline=""</code>, <code>encoding="utf-8"</code>)</td>
    </tr>
  </tbody>
</table>

<h3>CRUD-функции</h3>

<table>
  <thead>
    <tr><th>Функция</th><th>Что делает</th><th>Возвращает</th></tr>
  </thead>
  <tbody>
    <tr>
      <td><code>add_student(path, student)</code></td>
      <td>валидирует запись (<code>validate_student</code>) и дописывает в конец</td>
      <td>—</td>
    </tr>
    <tr>
      <td><code>list_students(path, sort_by=None)</code></td>
      <td>все студенты; <code>sort_by ∈ {None, "fio", "gpa"}</code>, иначе
          <code>ValueError</code></td>
      <td><code>list[dict]</code></td>
    </tr>
    <tr>
      <td><code>find_students(path, substr)</code></td>
      <td>поиск по подстроке в <code>fio</code> без учёта регистра</td>
      <td><code>list[dict]</code></td>
    </tr>
    <tr>
      <td><code>remove_student(path, fio)</code></td>
      <td>удаляет <strong>все</strong> записи с таким ФИО</td>
      <td><code>int</code> — количество удалённых</td>
    </tr>
    <tr>
      <td><code>update_student(path, fio, **fields)</code></td>
      <td>обновляет <strong>первую</strong> запись с таким ФИО; неизвестный
          ключ → <code>KeyError</code>; результат валидируется</td>
      <td><code>True</code> / <code>False</code></td>
    </tr>
  </tbody>
</table>

<h3>Общий контракт</h3>

<ul>
  <li><strong>Путь — всегда первый аргумент.</strong> Это и есть «состояние»,
      которое передаётся явно. Во втором семестре этот аргумент превратится
      в <code>self</code>, а функции — в методы класса.</li>
  <li><strong>Читающие операции</strong> (<code>list</code>, <code>find</code>)
      файл не трогают.</li>
  <li><strong>Изменяющие операции</strong> (<code>add</code>, <code>remove</code>,
      <code>update</code>) работают по схеме «загрузить → изменить →
      сохранить».</li>
  <li><strong>Валидация на входе и на выходе.</strong>
      <code>add_student</code> и <code>update_student</code> не сохраняют
      запись, не прошедшую <code>validate_student</code> из ЛР8.</li>
</ul>

<h2 id="cli">6. CLI <code>src/lab09/cli_students.py</code></h2>

<p>
Построен на <code>argparse</code>. Общий флаг <code>--db</code> (по умолчанию
<code>data/lab09/students.csv</code>) работает для всех подкоманд.
</p>

<table>
  <thead>
    <tr><th>Подкоманда</th><th>Аргументы</th><th>Что делает</th></tr>
  </thead>
  <tbody>
    <tr>
      <td><code>add</code></td>
      <td><code>--fio</code>, <code>--birthdate</code>, <code>--group</code>,
          <code>--gpa</code> (все обязательны)</td>
      <td>добавить студента</td>
    </tr>
    <tr>
      <td><code>list</code></td>
      <td><code>[--sort fio|gpa]</code></td>
      <td>вывести всех, опционально отсортировать</td>
    </tr>
    <tr>
      <td><code>find</code></td>
      <td><code>--q &lt;подстрока&gt;</code></td>
      <td>поиск по подстроке в ФИО</td>
    </tr>
    <tr>
      <td><code>remove</code></td>
      <td><code>--fio &lt;ФИО&gt;</code></td>
      <td>удалить, напечатать число удалённых</td>
    </tr>
    <tr>
      <td><code>update</code></td>
      <td><code>--fio &lt;ФИО&gt; [--gpa] [--group] [--birthdate]</code></td>
      <td>обновить первое совпадение</td>
    </tr>
  </tbody>
</table>

<p>
Реализация — «dispatch через <code>set_defaults(func=...)</code>»: каждая
подкоманда регистрирует свою функцию, <code>main</code> вызывает
<code>args.func(args)</code>. Без <code>if/elif</code> по имени команды,
добавление новой подкоманды — 3 строки.
</p>

<h2 id="validation">7. Валидация</h2>

<p>
Заголовок CSV должен быть <strong>строго</strong>
<code>fio,birthdate,group,gpa</code>. Любое расхождение (другой порядок,
лишние/недостающие колонки) → <code>ValueError</code> при
<code>load_students</code>.
</p>

<p>
Каждая запись при чтении и при записи проходит <code>validate_student</code>
из ЛР8 (тип <code>gpa</code>, диапазон, формат даты — конкретные правила
смотрите в ЛР8).
</p>

<p>Пример ошибки валидации при добавлении:</p>

<pre><code>$ python -m src.lab09.cli_students add \
    --fio "Тестов Тест" --birthdate 2007-01-01 \
    --group "БИВТ-26-6-1" --gpa 99
Ошибка: Некорректная запись студента: {'fio': 'Тестов Тест', ...}
$ echo $?
1</code></pre>

<h2 id="demo">8. Сценарий демонстрации</h2>

<p>Порядок команд для скриншотов:</p>

<ol>
  <li><strong>Список без сортировки</strong> — <code>list</code></li>
  <li><strong>Список с сортировкой по gpa</strong> — <code>list --sort gpa</code></li>
  <li><strong>Добавление</strong> — <code>add --fio ... --gpa 4.5</code></li>
  <li><strong>Список после добавления</strong> — <code>list</code>
      (новый студент в конце)</li>
  <li><strong>Поиск</strong> — <code>find --q "Иван"</code></li>
  <li><strong>Обновление</strong> — <code>update --fio "Иванов Иван" --gpa 4.9</code></li>
  <li><strong>Удаление</strong> — <code>remove --fio "Сидоров Олег"</code>
      → <code>Удалено записей: 1</code></li>
  <li><strong>Ошибка валидации gpa</strong> —
      <code>add --fio ... --gpa 99</code> → сообщение в stderr, код 1</li>
</ol>

<p>Итоговый <code>data/lab09/students.csv</code> после сценария:</p>

<pre><code>fio,birthdate,group,gpa
Иванов Иван,2007-10-10,БИВТ-26-6-1,4.9
Петрова Анна,2007-03-15,БИВТ-26-6-1,4.8
Кузнецов Пётр,2007-05-20,БИВТ-26-6-2,4.5</code></pre>

<h2 id="screens">9. Скриншоты (<code>images/lab09/</code>)</h2>

<ul>
  <li><code>01_add.png</code> — добавление студента</li>
  <li><code>02_list.png</code> — вывод списка без сортировки</li>
  <li><code>03_list_sorted.png</code> — вывод с <code>--sort gpa</code></li>
  <li><code>04_find.png</code> — поиск по подстроке</li>
  <li><code>05_update.png</code> — обновление записи</li>
  <li><code>06_remove.png</code> — удаление записи (видно число удалённых)</li>
  <li><code>07_validation_error.png</code> — ошибка при <code>--gpa 99</code>
      (сообщение в stderr, код 1)</li>
</ul>

<h2 id="deliver">10. Что сдаётся</h2>

<ul>
  <li><code>src/lab09/group.py</code></li>
  <li><code>src/lab09/cli_students.py</code></li>
  <li><code>src/lab09/__init__.py</code></li>
  <li><code>data/lab09/students.csv</code> (заголовок + 3+ записи)</li>
  <li><code>images/lab09/*.png</code> (7 скриншотов по списку выше)</li>
  <li><code>README.md</code> / этот <code>README.html</code></li>
</ul>

<h2 id="limits">11. Известные ограничения (сознательные)</h2>

<ul>
  <li><strong>Нет блокировок файла.</strong> Одновременный запуск двух CLI
      может привести к потере данных (последний перезаписал файл). Для
      учебной лабы этого достаточно.</li>
  <li><strong><code>remove_student</code> удаляет все совпадения по ФИО.</strong>
      Это требование задания; если нужна более тонкая логика — удаляйте по
      другому ключу.</li>
  <li><strong><code>update_student</code> обновляет только первое
      совпадение.</strong> Второй и далее дубликаты остаются как есть.</li>
  <li><strong>Нет транзакций.</strong> Если <code>save_students</code> упадёт
      посередине записи, файл может остаться частично записанным. Для учебных
      целей допустимо; в реальном коде — пишите во временный файл и делайте
      <code>os.replace</code>.</li>
</ul>

<h2 id="lab08">12. Связь с ЛР8</h2>

<p>
ЛР9 <strong>не переопределяет</strong> модель студента — она импортируется
из <code>src/lab08/models.py</code>:
</p>

<pre><code>from src.lab08.models import (
    STUDENT_FIELDS,      # ["fio", "birthdate", "group", "gpa"]
    student_from_dict,   # dict[str,str] -&gt; dict с gpa: float
    validate_student,    # bool
    format_student,      # dict -&gt; строка для print
)</code></pre>

<div class="callout ok">
  Если в ЛР8 этих функций нет — реализуйте их там; ЛР9 опирается на этот
  контракт.
</div>

<footer>
  Лабораторная работа №9 · CRUD над студентами в CSV ·
  сгенерировано из <code>README.md</code>
</footer>

</body>
</html>