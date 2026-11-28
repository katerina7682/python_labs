<h1 align="center">ЛР8 — Модель данных без классов: запись Student</h1>

<p align="center">
  <em>Словарь с фиксированными ключами · валидация · JSON-сериализация</em>
</p>

<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/python-3.9%2B-blue">
  <img alt="JSON" src="https://img.shields.io/badge/serialization-JSON-green">
  <img alt="Policy" src="https://img.shields.io/badge/policy-strict-red">
  <img alt="Status" src="https://img.shields.io/badge/status-done-brightgreen">
</p>

<hr>

<h2>📖 О чём эта работа</h2>

<p>
  В этой лабораторной <b>модель данных описывается без классов</b> — как обычный
  <code>dict</code> с фиксированным набором ключей. Запись проходит через:
</p>

<ol>
  <li><b>конструктор</b> — <code>make_student</code> собирает и валидирует поля;</li>
  <li><b>валидатор</b> — <code>validate_student</code> проверяет готовый словарь;</li>
  <li><b>сериализацию</b> — экспорт/импорт в JSON;</li>
  <li><b>политику обработки ошибок</b> — <b>strict</b>: первая битая запись роняет чтение с понятным сообщением.</li>
</ol>

<blockquote>
  <b>Связь с другими ЛР:</b> инициалы для красивого вывода — из ЛР1,
  работа с файлами и сериализация — из ЛР5.
  Во втором семестре эта же запись станет классом.
</blockquote>

<hr>

<h2>🗂 Структура репозитория</h2>

<pre>
python_labs/
├─ README.md
├─ src/
│  ├─ lib/
│  └─ lab08/
│     ├─ __init__.py
│     ├─ models.py        ← запись + 6 функций
│     ├─ serialize.py     ← 2 функции JSON
│     └─ README.md        ← этот отчёт
├─ data/
│  └─ lab08/
│     ├─ students_input.json
│     ├─ students_bad.json
│     └─ students_output.json
├─ images/
│  └─ lab08/
└─ demo.py
</pre>

<hr>

<h2>🧩 Структура записи Student</h2>

<p>
  Запись — это <code>dict</code>, у которого <b>ровно</b> четыре ключа.
  Набор зафиксирован константой:
</p>

<pre><code>STUDENT_FIELDS = ("fio", "birthdate", "group", "gpa")</code></pre>

<table>
  <thead>
    <tr>
      <th align="left">Поле</th>
      <th align="left">Тип</th>
      <th align="left">Правило</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>fio</code></td>
      <td><code>str</code></td>
      <td>после <code>.strip()</code> непустая строка</td>
    </tr>
    <tr>
      <td><code>birthdate</code></td>
      <td><code>str</code></td>
      <td>ровно <code>YYYY-MM-DD</code>, реально существующая дата, не в будущем</td>
    </tr>
    <tr>
      <td><code>group</code></td>
      <td><code>str</code></td>
      <td>после <code>.strip()</code> непустая строка</td>
    </tr>
    <tr>
      <td><code>gpa</code></td>
      <td><code>float</code></td>
      <td>
        <code>0 &le; gpa &le; 5</code>;
        <code>int</code> приводится к <code>float</code>;
        <code>bool</code> запрещён
      </td>
    </tr>
  </tbody>
</table>

<p>Пример записи:</p>

<pre><code>{
  "fio": "Иванов Иван Иванович",
  "birthdate": "2007-05-14",
  "group": "БИВТ-26-6-1",
  "gpa": 4.3
}</code></pre>

<hr>

<h2>🧠 API модуля <code>models.py</code></h2>

<p>Ровно шесть функций из задания A.</p>

<table>
  <thead>
    <tr>
      <th align="left">Функция</th>
      <th align="left">Что делает</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>make_student(fio, birthdate, group, gpa) → dict</code></td>
      <td>конструктор: валидирует каждое поле, <code>gpa</code> приводит к <code>float</code>, возвращает новую запись</td>
    </tr>
    <tr>
      <td><code>validate_student(rec) → None</code></td>
      <td>проверяет <code>set(rec) == set(STUDENT_FIELDS)</code> и каждое значение; при ошибке — <code>ValueError</code></td>
    </tr>
    <tr>
      <td><code>student_age(rec, today=None) → int</code></td>
      <td>полных лет на дату <code>today</code> (по умолчанию — сегодня); учитывает, был ли уже день рождения</td>
    </tr>
    <tr>
      <td><code>format_student(rec) → str</code></td>
      <td><code>"Иванов И.И. (БИВТ-26-6-1), 19 лет, GPA 4.30"</code></td>
    </tr>
    <tr>
      <td><code>student_to_dict(rec) → dict</code></td>
      <td>возвращает <b>копию</b> записи (не тот же самый объект) для сериализации</td>
    </tr>
    <tr>
      <td><code>student_from_dict(d) → dict</code></td>
      <td>десериализация: строгий набор ключей, <code>gpa = float(d["gpa"])</code>, вызов <code>make_student</code></td>
    </tr>
  </tbody>
</table>

<hr>

<h2>💾 API модуля <code>serialize.py</code></h2>

<p>Ровно две функции из задания B.</p>

<table>
  <thead>
    <tr>
      <th align="left">Функция</th>
      <th align="left">Что делает</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>students_to_json(students, path)</code></td>
      <td>сохраняет список записей в JSON-массив (<code>ensure_ascii=False</code>, <code>indent=2</code>)</td>
    </tr>
    <tr>
      <td><code>students_from_json(path) → list[dict]</code></td>
      <td>читает JSON-массив; каждую запись прогоняет через <code>student_from_dict</code>; политика — <b>strict</b></td>
    </tr>
  </tbody>
</table>

<hr>

<h2>🚨 Политика обработки битых записей — <code>strict</code></h2>

<p align="center">
  <img alt="Policy strict" src="https://img.shields.io/badge/policy-STRICT-critical?style=for-the-badge">
</p>

<p>
  При чтении JSON первая же невалидная запись приводит к
  <code>ValueError</code> с указанием <b>номера записи</b> (с нуля) и
  <b>причины</b>.
</p>

<p><b>Почему не skip:</b></p>
<ul>
  <li>программа не должна молча работать с неполным набором студентов;</li>
  <li>ошибка, обнаруженная позже в неожиданном месте, дороже, чем явное падение сразу;</li>
  <li>сообщение об ошибке содержит всё, чтобы починить исходные данные.</li>
</ul>

<p>Пример:</p>

<pre><code>&gt;&gt;&gt; students_from_json("data/lab08/students_bad.json")
ValueError: record #1: birthdate: '2003-02-30' is not a real date
(day is out of range for month)</code></pre>

<details>
  <summary><b>Что содержит сообщение</b></summary>
  <ul>
    <li><code>record #1</code> — индекс записи в JSON-массиве (0-based);</li>
    <li><code>birthdate</code> — имя проблемного поля;</li>
    <li><code>'2003-02-30'</code> — невалидное значение;</li>
    <li><code>(day is out of range for month)</code> — исходная причина от <code>datetime</code>.</li>
  </ul>
</details>

<hr>

<h2>▶️ Примеры запуска</h2>

<details open>
  <summary><b>1. Создание записи и красивый вывод</b></summary>

<pre><code>from src.lab08.models import make_student, format_student

s = make_student("Иванов Иван Иванович", "2007-05-14", "БИВТ-26-6-1", 4.3)
print(s)
print(format_student(s))</code></pre>

<p>Вывод:</p>

<pre><code>{'fio': 'Иванов Иван Иванович', 'birthdate': '2007-05-14', 'group': 'БИВТ-26-6-1', 'gpa': 4.3}
Иванов И.И. (БИВТ-26-6-1), 19 лет, GPA 4.30</code></pre>
</details>

<p><em>Возраст зависит от текущей даты; в примерах выше он показан на момент
написания отчёта.</em></p>

<details>
  <summary><b>2. Возраст учитывает день рождения</b></summary>

<pre><code>from datetime import date
from src.lab08.models import make_student, student_age

s = make_student("Тестов Тест Тестович", "2007-09-20", "X-1", 4.0)
print(student_age(s, today=date(2026, 9, 19)))  # 18 — ДР ещё не наступил
print(student_age(s, today=date(2026, 9, 20)))  # 19 — ДР уже наступил</code></pre>

<p>Вывод:</p>

<pre><code>18
19</code></pre>
</details>

<details>
  <summary><b>3. Валидация: несуществующая дата <code>2003-02-30</code></b></summary>

<pre><code>make_student("Петров Пётр Петрович", "2003-02-30", "X-1", 4.0)</code></pre>

<p>Вывод:</p>

<pre><code>ValueError: birthdate: '2003-02-30' is not a real date
(day is out of range for month)</code></pre>
</details>

<details>
  <summary><b>4. Валидация: <code>gpa = 7</code></b></summary>

<pre><code>make_student("Сидоров Сидор Сидорович", "2007-01-01", "X-2", 7)</code></pre>

<p>Вывод:</p>

<pre><code>ValueError: gpa: must be between 0 and 5, got 7</code></pre>
</details>

<details>
  <summary><b>5. <code>student_to_dict</code> — это копия, а не та же запись</b></summary>

<pre><code>from src.lab08.models import make_student, student_to_dict

s = make_student("Иванов Иван Иванович", "2007-05-14", "БИВТ-26-6-1", 4.3)
copy = student_to_dict(s)
copy["gpa"] = 0.0
print(s["gpa"], copy["gpa"])   # 4.3 0.0 — оригинал не тронут</code></pre>

<p>Вывод:</p>

<pre><code>4.3 0.0</code></pre>
</details>

<details>
  <summary><b>6. JSON туда-обратно (round-trip)</b></summary>

<pre><code>from src.lab08.models import make_student, format_student
from src.lab08.serialize import students_to_json, students_from_json

students = [
    make_student("Иванов Иван Иванович", "2007-05-14", "БИВТ-26-6-1", 4.3),
    make_student("Петрова Мария Сергеевна", "2006-11-02", "БИВТ-26-6-1", 4.75),
]
students_to_json(students, "data/lab08/students_output.json")
for rec in students_from_json("data/lab08/students_output.json"):
    print(format_student(rec))</code></pre>

<p>Вывод:</p>

<pre><code>Иванов И.И. (БИВТ-26-6-1), 19 лет, GPA 4.30
Петрова М.С. (БИВТ-26-6-1), 20 лет, GPA 4.75</code></pre>
</details>

<p><em>Возраст зависит от текущей даты; в примерах выше он показан на момент
написания отчёта.</em></p>

<details>
  <summary><b>7. Strict на файле с битой записью</b></summary>

<pre><code>from src.lab08.serialize import students_from_json

students_from_json("data/lab08/students_bad.json")</code></pre>

<p>Вывод:</p>

<pre><code>ValueError: record #1: birthdate: '2003-02-30' is not a real date
(day is out of range for month)</code></pre>
</details>

<hr>

<h2>📄 Примеры JSON</h2>

<h3>До — <code>data/lab08/students_input.json</code></h3>

<pre><code>[
  {
    "fio": "Иванов Иван Иванович",
    "birthdate": "2007-05-14",
    "group": "БИВТ-26-6-1",
    "gpa": 4.3
  },
  {
    "fio": "Петрова Мария Сергеевна",
    "birthdate": "2006-11-02",
    "group": "БИВТ-26-6-1",
    "gpa": 4.75
  },
  {
    "fio": "Сидоров Алексей Петрович",
    "birthdate": "2007-09-20",
    "group": "БИВТ-26-6-2",
    "gpa": 3.8
  }
]</code></pre>

<h3>Битые записи — <code>data/lab08/students_bad.json</code></h3>

<pre><code>[
  {
    "fio": "Иванов Иван Иванович",
    "birthdate": "2007-05-14",
    "group": "БИВТ-26-6-1",
    "gpa": 4.3
  },
  {
    "fio": "Петров Пётр Петрович",
    "birthdate": "2003-02-30",
    "group": "БИВТ-26-6-1",
    "gpa": 4.0
  },
  {
    "fio": "Сидоров Алексей Петрович",
    "birthdate": "2007-09-20",
    "group": "БИВТ-26-6-2",
    "gpa": 7
  }
]</code></pre>

<h3>После — <code>data/lab08/students_output.json</code></h3>

<pre><code>[
  {
    "fio": "Иванов Иван Иванович",
    "birthdate": "2007-05-14",
    "group": "БИВТ-26-6-1",
    "gpa": 4.3
  },
  {
    "fio": "Петрова Мария Сергеевна",
    "birthdate": "2006-11-02",
    "group": "БИВТ-26-6-1",
    "gpa": 4.75
  }
]</code></pre>

<p>
  Отличие от входа: записи прошли через <code>student_to_dict</code> —
  <code>gpa</code> уже гарантированно <code>float</code>, ключи ровно по
  <code>STUDENT_FIELDS</code>.
</p>

<hr>

<h2>✅ Чек-лист по заданию</h2>

<table>
  <thead>
    <tr>
      <th align="left">Требование</th>
      <th align="left">Где</th>
      <th align="center">Готово</th>
    </tr>
  </thead>
  <tbody>
    <tr><td><code>STUDENT_FIELDS</code></td><td><code>models.py</code></td><td align="center">✅</td></tr>
    <tr><td>6 функций модели</td><td><code>models.py</code></td><td align="center">✅</td></tr>
    <tr><td>валидация ключей</td><td><code>validate_student</code>, <code>student_from_dict</code></td><td align="center">✅</td></tr>
    <tr><td>валидация даты (существование, не будущее)</td><td><code>make_student</code>, <code>validate_student</code></td><td align="center">✅</td></tr>
    <tr><td>валидация <code>gpa</code> (<code>0..5</code>, не <code>bool</code>)</td><td><code>make_student</code>, <code>validate_student</code></td><td align="center">✅</td></tr>
    <tr><td>2 функции сериализации</td><td><code>serialize.py</code></td><td align="center">✅</td></tr>
    <tr><td>политика битых записей описана</td><td>этот раздел</td><td align="center">✅</td></tr>
    <tr><td>примеры JSON (input / bad / output)</td><td><code>data/lab08/</code></td><td align="center">✅</td></tr>
  </tbody>
</table>

<hr>

<h2>🖼 Скриншоты</h2>

<p>Скриншоты работы лежат в <code>images/lab08/</code>:</p>

<ol>
  <li><code>roundtrip.png</code> — корректные записи туда-обратно;</li>
  <li><code>bad_date.png</code> — запись с датой <code>2003-02-30</code>;</li>
  <li><code>bad_gpa.png</code> — запись с <code>gpa = 7</code>.</li>
</ol>

<hr>

<p align="center">
  <em>ЛР8 · Python · модель данных без классов · словарь + валидация + JSON</em>
</p>