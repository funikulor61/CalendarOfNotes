# otrisovka_signal — Календарик-заметки

<h1 align="center">🗓 Календарик-заметки на PyQt6</h1>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/PyQt6-6.x-41CD52?logo=qt&logoColor=white" alt="PyQt6">
  <img src="https://img.shields.io/badge/holidays-BY-8A2BE2" alt="holidays">
  <img src="https://img.shields.io/badge/Хранение-CSV-orange" alt="CSV">
  <img src="https://img.shields.io/badge/Чтение-15%20минут-blue" alt="Time">
</p>

<p align="center">
  Настольный календарь-планировщик: месяц одной сеткой, задачи на день с галочками,<br>
  прогресс-бар, праздники Беларуси и две темы оформления.<br>
  Ниже — как он устроен: схема приложения, скриншоты и разбор кода по методам.
</p>

<p align="center">
  <img src="img/app_light.png" width="420" alt="Главное окно, светлая тема">
  <img src="img/app_dark.png" width="420" alt="Главное окно, тёмная тема">
</p>

---

## 📑 Содержание

1. [Что умеет приложение](#1-что-умеет-приложение)
2. [Как запустить](#2-как-запустить)
3. [Схема приложения](#3-схема-приложения)
4. [Хранение данных: CSV](#4-хранение-данных-csv)
5. [Разбор кода по блокам](#5-разбор-кода-по-блокам)
6. [Сигналы: кто кого вызывает](#6-сигналы-кто-кого-вызывает)
7. [Календарь и праздники](#7-календарь-и-праздники)
8. [Темизация](#8-темизация)
9. [Известные особенности кода](#9-известные-особенности-кода)

---

## 1. Что умеет приложение

| Возможность | Как выглядит в коде |
|---|---|
| Календарь на месяц (сетка `Пн…Вс`) | `calenda()` → `QGridLayout` из `QPushButton` |
| Переключение месяца и года | два `QSpinBox` → `checkerSpinValue()` |
| Задачи на выбранный день, с галочками | `QListWidget` + `loadTasks()` |
| Добавить / изменить / удалить задачу | кнопки → `saving()` / `editing()` / `deleting()` |
| Прогресс выполнения дня в % | `editProgress()` → `QProgressBar` |
| Праздники Беларуси 1980–2060, красные дни | `holidays.BY(...)` → `dates_dict` |
| Выходные подсвечены, у праздника — тултип | `setStyleSheet` + `setToolTip` |
| Светлая и тёмная тема | `DARK_THEME` / `LIGHT_THEME` → QSS |
| Все задачи хранятся в `output.csv` | модуль `csv`, кодировка `utf-8-sig` |

```
┌────────────────────────────────────────────────┐
│ [2026 ▲▼] [12 ▲▼]        ← QSpinBox год/месяц │
├────────────────────────────────────────────────┤
│  Пн  Вт  Ср  Чт  Пт  Сб  Вс   ← QLabel, красные│
│ ┌──┐┌──┐┌──┐┌──┐┌──┐┌──┐┌──┐                   │
│ │ 1││ 2││ 3││ 4││ 5││ 6││ 7│  ← QPushButton,  │
│ └──┘└──┘└──┘└──┘└──┘└──┘└──┘    checkable     │
│   …  (calendar.monthcalendar)                  │
├────────────────────────────────────────────────┤
│ Праздник: Новый год          ← holidayLabel    │
│ ☑ Купить ёлку                ← QListWidget      │
│ ☐ Сдать проект                                  │
│ ▓▓▓▓▓▓▓▓░░░░░░░░  33%        ← QProgressBar    │
│ ┌ Введите задачу…           ← QTextEdit        │
│ [Сохранить] [Редактировать] [Удалить задачу]    │
├────────────────────────────────────────────────┤
│  (Календарь)  (Настройки)     ← QTabWidget      │
└────────────────────────────────────────────────┘
```

---

## 2. Как запустить

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .\.venv\Scripts\Activate.ps1
pip install PyQt6 holidays
python otrisovka_signal.py
```

Требования:

- **Python 3.10+** (f-строки, Qt6-enum'ы)
- **PyQt6** — интерфейс
- **holidays** — база праздников Беларуси (`holidays.BY`), язык русский
- файл иконки `pokemon_logo_icon_248810.ico` рядом со скриптом — если его нет, окно откроется без иконки

При первом запуске рядом со скриптом автоматически создаётся `output.csv` с шапкой:

```
дата;текст;статус
```

---

## 3. Схема приложения

Окно (`QMainWindow`) → центральный виджет `QTabWidget` → две вкладки:

```mermaid
flowchart TD
    A[QMainWindow CounterWindow] --> B[QTabWidget tabs]
    B --> C["tab1 «Календарь»<br/>third_root: QVBoxLayout"]
    B --> D["tab2 «Настройки»<br/>SecondTab"]
    C --> E[first_root: QHBoxLayout]
    C --> F[second_root: QGridLayout]
    C --> G[holidayLabel / listTasks / progress / editPlace / 3 кнопки]
    E --> E1[sp_year QSpinBox]
    E --> E2[sp_month QSpinBox]
    D --> D1[combo: Светлая / Темная]
    D1 -->|"theme_change(str)"| A
    F --> F1["QPushButton × дни месяца"]
```

Вложенность layout'ов:

```
third_root (QVBoxLayout)           ← скелет вкладки «Календарь»
├── first_root (QHBoxLayout)       ← ряд: [год ▲▼] [месяц ▲▼]
├── second_root (QGridLayout)      ← календарь 7×7
├── holidayLabel                    ← красная строка «Праздник: …»
├── listTasks (QListWidget, h=250)  ← задачи дня с галочками
├── progress (QProgressBar)         ← % выполненных задач
├── editPlace (QTextEdit)           ← ввод текста задачи
└── saveBtn / editBtn / delBtn      ← ряд из трёх кнопок
```

---

## 4. Хранение данных: CSV

Все задачи лежат в одном файле `output.csv` (UTF-8 с BOM — `utf-8-sig`, чтобы Excel открывал без танцев):

```csv
дата,текст,статус
16.12.2026,Сдать PyQt-проект,0
16.12.2026,Купить ёлку к Новому году,1
15.12.2026,Написать README,1
```

| Колонка | Формат | Значение |
|---|---|---|
| `дата` | `Д.М.ГГГГ` без ведущих нулей (`16.12.2026`) | ключ дня |
| `текст` | любая строка | текст задачи |
| `статус` | `0` / `1` | галочка: не сделано / сделано |

Схема работы с файлом — «прочитал все строки → изменил нужную → перезаписал файл целиком»:

```mermaid
flowchart LR
    A[событие] --> B["open('output.csv', 'r')<br/>rows = list(csv.reader)"]
    B --> C{тип события}
    C -->|сохранить| D["новая строка → append<br/>либо row[1] = новый текст"]
    C -->|удалить| E["rows.remove(row)"]
    C -->|галочка| F["row[2] = '1' / '0'"]
    D --> G
    E --> G
    F --> G
    G["open('output.csv', 'w')<br/>writer.writerows(rows)"] --> H[loadTasks - перечитать день]
```

> !!!!! Файл перезаписывается целиком после каждого действия. Для личного планировщика на десятки строк это нормально; для сотен задач и многопользовательского режима нужна нормальная БД (SQLite).

---

## 5. Разбор кода по блокам

### 5.1 `CounterWindow.__init__` — порядок инициализации

```python
self.day = 1                    # выбранный день
self.day_buttons = []           # ссылки на кнопки-дни
self.editing_text = None        # текст задачи в режиме редактирования

self.createWindow()             # заголовок, размер 700×700
self.makeCSV()                  # создать output.csv, если нет
self.createFirstLine()          # QSpinBox года и месяца

by_holidays = holidays.BY(years=range(1980, 2061), language="ru")
self.dates_dict = { d.strftime("%d.%m.%Y"): name ... }   # {'08.03.2026': '8 Марта'}

self.componentsINIT()           # все виджеты вкладки «Календарь»
self.setupLayouts()             # layouts + QTabWidget + коннект темы
self.calenda()                  # построить сетку месяца
self.loadTasks()                # загрузить задачи текущего дня
```

| Шаг | Метод | Зачем |
|---|---|---|
| 1 | `createWindow()` | `setWindowTitle('Календарик-заметки')`, `resize(700, 700)` |
| 2 | `makeCSV()` | если `output.csv` нет — создать с шапкой `дата, текст, статус` |
| 3 | `createFirstLine()` | `sp_year` (1980–2060, default 2026), `sp_month` (1–12, default 12) |
| 4 | словарь праздников | `holidays.BY` за 80 лет, ключ `%d.%m.%Y` |
| 5 | `componentsINIT()` | список задач, прогресс-бар, поле ввода, 3 кнопки |
| 6 | `setupLayouts()` | сборка интерфейса, вкладки, старт со светлой темы |
| 7 | `calenda()` + `loadTasks()` | отрисовать месяц и задачи дня №1 |

### 5.2 `calenda()` — построение сетки месяца

```python
# 1) освободить место от старой сетки
while self.second_root.count():
    item = self.second_root.takeAt(0)
    if item.widget():
        item.widget().deleteLater()

# 2) подписи дней недели; Сб и Вс — красным
for col, name in enumerate(["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]):
    ...
    if col in (5, 6):
        lbl.setStyleSheet("color: #d9534f; font-weight: bold;")

# 3) calendar.monthcalendar отдаёт недели списками, 0 = пустая клетка
for row, week in enumerate(calendar.monthcalendar(self.year, self.month), start=1):
    for col, day in enumerate(week):
        if day != 0:
            btnDays = QPushButton(str(day))
            btnDays.setCheckable(True)             # кнопка-переключатель
            btnDays.setChecked(day == self.day)     # выбранный день
            ...
            btnDays.clicked.connect(lambda _, d=day: self.selectDay(d))
            self.day_buttons.append(btnDays)
```

Три состояния кнопки-дня:

```
обычный день      выходной (Сб/Вс)     праздник
┌────┐            ┌────┐               ┌────┐
│ 16 │            │ 19 │               │  8 │ ← + tooltip с названием
└────┘            └────┘               └────┘
  тема              #d9534f              #c12e2a
```

| Приём | Где | Что даёт |
|---|---|---|
| `setCheckable(True)` | каждая кнопка дня | день «нажат» = выбран |
| `lambda _, d=day` | `clicked.connect` | привязка номера дня к кнопке в цикле |
| `deleteLater()` в цикле | очистка `second_root` | старые кнопки не утекают в память |
| `calendar.monthcalendar` | сетка | недели автоматически, `0` = пусто |

### 5.3 CRUD задач: сохранение, редактирование, удаление

**Сохранить (`saving`)**

```python
self.text = self.editPlace.toPlainText().strip()
if not self.text:
    QMessageBox.warning(self, "Внимание", "Вы не выбрали обьект редактирования")
else:
    date = f"{self.day}.{self.month}.{self.year}"
    if self.editing_text is not None:          # режим редактирования
        ...  # найти строку с editing_text и заменить текст
    else:                                      # новая задача
        csv.writer(f).writerow([date, self.text, '0'])
self.editPlace.clear()
self.loadTasks()
```

**Редактировать (`editing`)**

```python
current_item = self.listTasks.currentItem()
if not current_item:
    QMessageBox.warning(self, "Внимание", "Вы не выбрали обьект редактирования")
else:
    self.editing_text = current_item.text()   # запомнить, ЧТО меняем
    self.editPlace.setText(self.editing_text) # и показать в поле ввода
```

**Удалить (`deleting`)**

```mermaid
flowchart TD
    A[Нажата «Удалить задачу»] --> B{Есть выбранная задача?}
    B -- нет --> C[QMessageBox.warning «не выбрали»]
    B -- да --> D["QMessageBox.question<br/>'Действие необратимо.'"]
    D -- Yes --> E["удалить строку из CSV<br/>rows.remove(row)"]
    D -- No --> F[отмена]
    E --> G[loadTasks — обновить список]
    F --> G
```

<p align="center">
  <img src="img/dialog_delete.png" alt="Диалог удаления" width="260">
  <img src="img/dialog_warning.png" alt="Предупреждение" width="320">
</p>

### 5.4 `loadTasks()` и `editProgress()` — показ задач и прогресса

```python
self.listTasks.blockSignals(True)    # addItem не дёргает itemChanged
target_date = f"{self.day}.{self.month}.{self.year}"
if holiday_key in self.dates_dict:
    self.holidayLabel.setText(f"Праздник: {self.dates_dict[holiday_key]}")
    self.holidayLabel.show()
for date, text, status in csv.reader(f):
    if date == target_date:
        item = QListWidgetItem(text)
        item.setFlags(item.flags() | Qt.ItemFlag.ItemIsUserCheckable)
        item.setCheckState(Checked if status == '1' else Unchecked)
        self.listTasks.addItem(item)
self.listTasks.blockSignals(False)
```

Прогресс считается из галочек:

```python
percent = int((checked_count / total) * 100)
self.progress.setValue(percent)
```

<p align="center">
  <img src="img/calendar_grid.png" alt="Сетка календаря" width="560"><br>
  <em>Красные клетки — выходные и праздники (декабрь 2026, тёмная тема).</em>
  <br><br>
  <img src="img/app_holiday.png" alt="Выбранный праздник 8 марта" width="420"><br>
  <em>Выбран праздник 8 марта 2026: красная кнопка дня и строка «Праздник: …»</em>
</p>

---

## 6. Сигналы: кто кого вызывает

```mermaid
flowchart LR
    Y[sp_year.valueChanged] --> K[checkerSpinValue]
    M[sp_month.valueChanged] --> K
    K --> CA[calenda - перестроить сетку] --> LT[loadTasks]
    D[кнопка дня clicked] --> S[selectDay d]
    S --> LT
    S --> EP[editProgress]
    L[itemChanged галочка] --> SEP[saveEditProgress → CSV]
    SEP --> EP
    SB[saveBtn.clicked] --> SV[saving → CSV] --> LT
    EB[editBtn.clicked] --> ED[editing]
    DB[delBtn.clicked] --> DE[deleting → CSV] --> LT
    C[combo.currentTextChanged] -->|"theme_change"| CH[changeColor]
```

| Сигнал | Слот | Что происходит |
|---|---|---|
| `sp_year.valueChanged` / `sp_month.valueChanged` | `checkerSpinValue` | смена даты → перерисовать месяц и задачи |
| `btnDays.clicked` | `selectDay(day)` | выбор дня → выставить `checked`, загрузить задачи |
| `listTasks.itemChanged` | `saveEditProgress(item)` | галочка → статус `0/1` в CSV, прогресс |
| `saveBtn.clicked` | `saving` | новая задача или правка редактируемой |
| `editBtn.clicked` | `editing` | текст выбранной задачи — в поле ввода |
| `delBtn.clicked` | `deleting` | подтверждение → удаление строки из CSV |
| `combo.currentTextChanged` | `theme_change` (pyqtSignal) → `changeColor` | смена темы оформления |

Собственный сигнал объявлен во `SecondTab` и соединён со слотом главного окна — так смена темы в одной вкладке перекрашивает всё приложение:

```python
class SecondTab(QWidget):
    theme_change = pyqtSignal(str)              # объявление сигнала
    ...
    self.combo.currentTextChanged.connect(self.theme_change.emit)

# в CounterWindow.setupLayouts():
self.tab2.theme_change.connect(self.changeColor)
```

---

## 7. Календарь и праздники

```python
by_holidays = holidays.BY(years=range(1980, 2061), language="ru")
self.dates_dict = {
    d.strftime("%d.%m.%Y"): name
    for d, name in sorted(by_holidays.items())
}
```

| Элемент | Реализация |
|---|---|
| база праздников | `holidays.BY` (Беларусь), 1980–2060, названия на русском |
| ключ поиска | `%d.%m.%Y` с ведущими нулями — `08.03.2026` |
| подсказка у праздника | `setToolTip(name)` при наведении на красную кнопку |
| подсветка выходных | `col in (5, 6)` → стиль `#d9534f` |
| подсветка праздников | `#c12e2a`, перекрывает стиль выходного |
| строка «Праздник: …» | `holidayLabel` в `loadTasks()` — показывается, если день в `dates_dict` |

> !!!!! Ключ праздника пишется с ведущими нулями (`08.03.2026`), а ключ задач в CSV — без (`8.3.2026`). Причуду надо знать: `loadTasks` сверяет именно «сырой» `f"{self.day}.{self.month}.{self.year}"`. Подробнее — в разделе 9.

---

## 8. Темизация

Две палитры заданы словарями, а общий шаблон QSS — одна строка-функция:

```python
DARK_QSS = BASE_QSS.format(**DARK_THEME)     # подставить палитру в шаблон
LIGHT_QSS = BASE_QSS.format(**LIGHT_THEME)
```

| Роль | Тёмная | Светлая |
|---|---|---|
| фон `bg` | `#1e1f27` | `#f2f4fa` |
| поверхность `surface` | `#14151a` | `#ffffff` |
| акцент `accent` | `#7aa2f7` | `#4f7cff` |
| текст `text` | `#e8eaf0` | `#23283a` |
| успех `success` | `#9ece6a` | `#37d67a` |

Смена темы — метод главного окна, применяет QSS ко всему `QApplication`:

```python
def changeColor(self, theme):
    app = QApplication.instance()
    app.setStyle("Fusion")
    app.setStyleSheet(DARK_QSS if theme == "Темная" else LIGHT_QSS)
```

<p align="center">
  <img src="img/app_settings_dark.png" alt="Вкладка настроек, тёмная тема" width="420"><br>
  <em>Вкладка «Настройки»: выбор темы через QComboBox → сигнал theme_change(str) → changeColor</em>
</p>

Фишки QSS-шаблона:

- `QProgressBar::chunk` — градиент `accent → success`: полоса «зеленеет» к концу;
- `QTabBar::tab:selected` — активная вкладка красится акцентом;
- `QPushButton#primaryBtn` — стиль «главной» кнопки по objectName (заготовка: в приложении ни одна кнопка его пока не получает);
- все скруглённые рамки (`border-radius: 8px`) берут цвет из `{border}` палитры.

---

## 9. Известные особенности кода

Честный список мест, которые стоит знать перед изучением или доработкой:

| Место | Что происходит | Как правильно |
|---|---|---|
| `saveEditProgress` (строка 359) | `row[0] == date` — **без `self.`**, берётся имя `date` из `from datetime import date` | сравнивать с `self.date`, иначе галочки не сохраняются |
| `saveEditProgress` | формат даты без ведущих нулей — не совпадает с форматом `saving()` / `deleting()` | везде один формат даты, лучше `%d.%m.%Y` |
| `saving()` | предупреждение «Вы не выбрали обьект редактирования» при пустом поле | текст про пустой ввод, например «Введите текст задачи» |
| `deleting()` | `rows.remove(row)` + `break` — удаляется только первая совпадающая строка | дубликаты одинаковых задач останутся в файле |
| `loadTasks()` | распаковка `for date, text, status in csv.reader(f)` упадёт на пустой строке | проверять `len(row)` |
| темы QSS | кнопки дней красятся `setStyleSheet` — общая тема их не перекрашивает | стилизовать через динамические свойства |
| `makeCSV()` | файл создаётся в текущей рабочей папке | путь рядом со скриптом: `os.path.dirname(__file__)` |
| иконка | `QIcon("pokemon_logo_icon_248810.ico")` — файл должен лежать рядом | `QIcon(os.path.join(base, "pokemon_logo_icon_248810.ico"))` |

Эти места не критичны для личного использования, но полезны как учебные задачи «найди и почини».

---

<p align="center">
  Сделано с PyQt6 · праздники Belarus holidays · всё в одном CSV-файле
</p>
