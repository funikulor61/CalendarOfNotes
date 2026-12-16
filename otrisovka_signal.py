import sys
import calendar
import csv
from PyQt6.QtGui import QIcon
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtWidgets import (
    QApplication, QHBoxLayout, QLabel, QPushButton,
    QVBoxLayout, QWidget, QSpinBox, QGridLayout, QListWidgetItem, QListWidget,QTextEdit,QTabWidget, QLineEdit, QMainWindow,QProgressBar, QComboBox
)
import os
from PyQt6.QtWidgets import QMessageBox, QFileDialog, QInputDialog, QApplication
from PyQt6.QtGui import QPalette, QColor
import holidays
from datetime import date

DARK_THEME = {
    "bg": "#1e1f27",
    "surface": "#14151a",
    "surface_alt": "#2b2e3b",
    "hover": "#363a4a",
    "selected": "#3a415a",
    "text": "#e8eaf0",
    "text_muted": "#9aa1b5",
    "border": "#3a3d4d",
    "accent": "#7aa2f7",
    "accent_hover": "#89b4fa",
    "accent_fg": "#17181f",
    "success": "#9ece6a",
}

LIGHT_THEME = {
    "bg": "#f2f4fa",
    "surface": "#ffffff",
    "surface_alt": "#e7eaf4",
    "hover": "#e0e6f5",
    "selected": "#d6e2ff",
    "text": "#23283a",
    "text_muted": "#6a7186",
    "border": "#cfd5e6",
    "accent": "#4f7cff",
    "accent_hover": "#3d6ae6",
    "accent_fg": "#ffffff",
    "success": "#37d67a",
}

BASE_QSS = """
QWidget {{
    background-color: {bg};
    color: {text};
    font-size: 13px;
}}
QLabel {{ background: transparent; }}

QTabWidget::pane {{
    border: 1px solid {border};
    border-radius: 10px;
    top: -1px;
}}
QTabBar::tab {{
    background: {surface_alt};
    color: {text_muted};
    padding: 8px 24px;
    margin-right: 4px;
    border: 1px solid {border};
    border-bottom: none;
    border-top-left-radius: 8px;
    border-top-right-radius: 8px;
}}
QTabBar::tab:selected {{
    background: {bg};
    color: {accent};
    font-weight: 600;
}}
QTabBar::tab:hover:!selected {{ background: {hover}; }}

QPushButton {{
    background-color: {surface_alt};
    border: 1px solid {border};
    border-radius: 8px;
    padding: 7px 14px;
}}
QPushButton:hover {{
    background-color: {hover};
    border-color: {accent};
    color: {accent_hover};
}}
QPushButton:pressed {{ background-color: {bg}; }}
QPushButton:disabled {{
    color: {text_muted};
    background-color: {bg};
}}
QPushButton:checked, QPushButton#primaryBtn {{
    background-color: {accent};
    color: {accent_fg};
    border-color: {accent};
    font-weight: 600;
}}
QPushButton#primaryBtn:hover {{ background-color: {accent_hover}; }}

QTextEdit, QLineEdit, QSpinBox, QComboBox, QListWidget {{
    background-color: {surface};
    border: 1px solid {border};
    border-radius: 8px;
    padding: 5px 8px;
    selection-background-color: {accent};
    selection-color: {accent_fg};
    outline: none;
}}
QTextEdit:focus, QLineEdit:focus, QSpinBox:focus, QComboBox:focus {{
    border-color: {accent};
}}
QComboBox QAbstractItemView {{
    background-color: {surface};
    border: 1px solid {border};
    border-radius: 8px;
    selection-background-color: {accent};
    selection-color: {accent_fg};
}}
QSpinBox::up-button, QSpinBox::down-button, QComboBox::drop-down {{
    border: none;
    background: transparent;
    width: 20px;
}}
QSpinBox::up-arrow, QSpinBox::down-arrow, QComboBox::down-arrow {{
    width: 9px;
    height: 7px;
    background-color: {text_muted};
    border-radius: 2px;
}}

QListWidget {{ padding: 4px; }}
QListWidget::item {{ padding: 6px 10px; border-radius: 6px; }}
QListWidget::item:hover {{ background-color: {hover}; }}
QListWidget::item:selected {{ background-color: {selected}; color: {text}; }}
QListWidget::indicator {{
    width: 16px;
    height: 16px;
    border: 2px solid {border};
    border-radius: 4px;
    background: {surface};
    margin-right: 8px;
}}
QListWidget::indicator:hover {{ border-color: {accent}; }}
QListWidget::indicator:checked {{
    background-color: {accent};
    border-color: {accent};
}}

QProgressBar {{
    background-color: {surface_alt};
    border: 1px solid {border};
    border-radius: 9px;
    min-height: 18px;
    text-align: center;
}}
QProgressBar::chunk {{
    background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 {accent}, stop:1 {success});
    border-radius: 8px;
    margin: 1px;
}}

QScrollBar:vertical, QScrollBar:horizontal {{
    background: transparent;
    width: 10px;
    height: 10px;
    margin: 2px;
}}
QScrollBar::handle {{
    background: {border};
    border-radius: 4px;
    min-height: 30px;
    min-width: 30px;
}}
QScrollBar::handle:hover {{ background: {text_muted}; }}
QScrollBar::add-line, QScrollBar::sub-line, QScrollBar::add-page, QScrollBar::sub-page {{
    background: none;
    border: none;
}}
QToolTip {{
    background-color: {surface_alt};
    color: {text};
    border: 1px solid {border};
    padding: 4px 6px;
    border-radius: 6px;
}}
"""

DARK_QSS = BASE_QSS.format(**DARK_THEME)
LIGHT_QSS = BASE_QSS.format(**LIGHT_THEME)


class SecondTab(QWidget):
    theme_change = pyqtSignal(str)
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout()
        layout.addWidget(QLabel("Это интерфейс второй вкладки"))

        self.combo = QComboBox()
        self.combo.addItems(['Светлая', 'Темная'])
        self.combo.currentTextChanged.connect(self.theme_change.emit)

        layout.addWidget(self.combo)
        layout.addStretch()
        self.setLayout(layout)




class CounterWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.day = 1
        self.day_buttons = []
        self.editing_text = None
        self.createWindow()
        self.makeCSV()
        self.createFirstLine()

        by_holidays = holidays.BY(years=range(1980, 2061), language="ru")
        self.dates_dict = {
            d.strftime("%d.%m.%Y"): name 
            for d, name in sorted(by_holidays.items())
        }
        self.componentsINIT()
        self.setupLayouts()
        self.calenda()
        self.loadTasks()
        self.setWindowIcon(QIcon("pokemon_logo_icon_248810.ico"))

    def createWindow(self):
        self.setWindowTitle('Календарик-заметки')
        self.resize(700, 700)

    def createFirstLine(self):
        self.sp_month = QSpinBox()
        self.sp_month.setRange(1, 12)
        self.sp_month.setValue(12)
        self.sp_month.valueChanged.connect(self.checkerSpinValue)
        self.month = self.sp_month.value()

        self.sp_year = QSpinBox()
        self.sp_year.setRange(1980, 2060)
        self.sp_year.setValue(2026)
        self.sp_year.valueChanged.connect(self.checkerSpinValue)
        self.year = self.sp_year.value()

    def makeCSV(self):
        if not os.path.exists("output.csv"):
            with open("output.csv", "w", encoding="utf-8-sig", newline="") as f:
                csv.writer(f).writerow(["дата", "текст", "статус"])

    def calenda(self):
    # ===================================================
    # цикл для освобождения оперативки , после переключениz
        while self.second_root.count():
            item = self.second_root.takeAt(0)
            if item.widget():
                item.widget().deleteLater()
    # ===============================================
        self.day_buttons.clear()


        for col, name in enumerate(["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]):
            lbl = QLabel(name)
            lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
            if col in (5, 6):
                lbl.setStyleSheet("color: #d9534f; font-weight: bold;")
            self.second_root.addWidget(lbl, 0, col)

        for row, week in enumerate(calendar.monthcalendar(self.year, self.month), start=1):
            for col, day in enumerate(week):
                if day != 0:
                    btnDays = QPushButton(str(day))
                    btnDays.setCheckable(True)
                    btnDays.setChecked(day == self.day)

                    date_key = f"{day:02d}.{self.month:02d}.{self.year}"
                    is_holiday = date_key in self.dates_dict
                    if col in (5, 6):
                        btnDays.setStyleSheet("""
                            QPushButton {  background-color: #d9534f; color: white;}
                            QPushButton:checked { border: 2px solid #000000 }
                        """)

                    if is_holiday:
                        btnDays.setStyleSheet("""
                            QPushButton {  background-color: #c12e2a; color: white;}
                            QPushButton:checked { border: 2px solid #000000 }
                        """)
                        btnDays.setToolTip(self.dates_dict[date_key])

                    btnDays.clicked.connect(lambda _, d=day: self.selectDay(d))
                    self.second_root.addWidget(btnDays, row, col)
                    self.day_buttons.append(btnDays)

    def selectDay(self, day):
        self.day = day
        self.editing_text = None
        for btn in self.day_buttons:
            btn.setChecked(int(btn.text()) == day)
        self.loadTasks()
        self.editProgress()

    def componentsINIT(self):
        self.holidayLabel = QLabel("")
        self.holidayLabel.setStyleSheet("color: #d9534f; font-weight: bold;")
        self.holidayLabel.hide()

        self.listTasks = QListWidget() 
        self.listTasks.setFixedHeight(250) 
        self.listTasks.itemChanged.connect(self.saveEditProgress)      

        self.editPlace = QTextEdit()
        self.editPlace.setPlaceholderText("Введите задачу...")

        self.progress = QProgressBar()
        self.progress.setRange(0,100)
        self.progress.setValue(0)
        self.progress.setFormat("%p%")

        self.saveBtn = QPushButton('Сохранить')
        self.saveBtn.clicked.connect(self.saving)

        self.editBtn = QPushButton('Редактировать')
        self.editBtn.clicked.connect(self.editing)

        self.delBtn = QPushButton('Удалить задачу')
        self.delBtn.clicked.connect(self.deleting)


    def editProgress(self):
        total = self.listTasks.count()
        if total == 0:
            self.progress.setValue(0)
            return

        checked_count = 0
        for i in range(total):
            item = self.listTasks.item(i)
            if item.checkState() == Qt.CheckState.Checked:
                checked_count += 1

        percent = int((checked_count / total) * 100)
        self.progress.setValue(percent)

    def saveEditProgress(self,item):
        self.date = f"{self.day}.{self.month}.{self.year}"
        if item.checkState() == Qt.CheckState.Checked:
            status = '1'
        else:
            status = '0'


        with open("output.csv", "r", encoding="utf-8-sig", newline="") as f:
            rows = list(csv.reader(f))

        for row in rows:
            if row[0] == date and row[1] == item.text():
                row[2] = status
                break
        with open("output.csv", "w", encoding="utf-8-sig", newline="") as f:
            csv.writer(f).writerows(rows)

        self.editProgress()

    def deleting(self):
        current_item = self.listTasks.currentItem()
        if current_item == None:
            QMessageBox.warning(self, "Внимание", "Вы не выбрали обьект удаления")
        else:
            self.answer = QMessageBox.question(
                self, "Удалить?","Действие необратимо.",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
                QMessageBox.StandardButton.No
            )
            if self.answer == QMessageBox.StandardButton.Yes:

                current_item = self.listTasks.currentItem().text()
                date = f"{self.day}.{self.month}.{self.year}"
                with open("output.csv", "r", encoding="utf-8-sig", newline="") as f:
                    rows = list(csv.reader(f))
                for row in rows:
                    if len(row) >= 2 and row[0] == date and row[1] == current_item:
                        rows.remove(row)
                        break
                with open("output.csv", "w", encoding="utf-8-sig", newline="") as f:
                    csv.writer(f).writerows(rows)
                self.editing_text = None
                self.loadTasks()

            else:

                self.editing_text = None
                self.loadTasks()


    def saving(self):
        self.text = self.editPlace.toPlainText().strip()
        if not self.text:
            QMessageBox.warning(self, "Внимание", "Вы не выбрали обьект редактирования")
        else:
            date = f"{self.day}.{self.month}.{self.year}"

            if self.editing_text is not None:
                with open("output.csv", "r", encoding="utf-8-sig", newline="") as f:
                    rows = list(csv.reader(f))
                for row in rows:
                    if len(row) >= 2 and row[0] == date and row[1] == self.editing_text:
                        row[1] = self.text
                        break
                with open("output.csv", "w", encoding="utf-8-sig", newline="") as f:
                    csv.writer(f).writerows(rows)
                self.editing_text = None
            else:
                with open("output.csv", "a", encoding="utf-8-sig", newline="") as f:
                    csv.writer(f).writerow([date, self.text, '0'])

        self.editPlace.clear()
        self.loadTasks()

    def editing(self):
        current_item = self.listTasks.currentItem()
        if not current_item:
            QMessageBox.warning(self, "Внимание", "Вы не выбрали обьект редактирования")
        else:
            self.editing_text = current_item.text()
            self.editPlace.setText(self.editing_text)

    def loadTasks(self):
        self.listTasks.clear()
        self.listTasks.blockSignals(True)
        target_date = f"{self.day}.{self.month}.{self.year}"
        holiday_key = f"{self.day:02d}.{self.month:02d}.{self.year}"
        if holiday_key in self.dates_dict:
            self.holidayLabel.setText(f"Праздник: {self.dates_dict[holiday_key]}")
            self.holidayLabel.show()
        else:
            self.holidayLabel.hide()

        self.listTasks.clear()
        with open("output.csv", "r", encoding="utf-8-sig", newline="") as f:
            for date, text, status in csv.reader(f):
                if date == target_date:
                    item = QListWidgetItem(text)
                    item.setFlags(item.flags() | Qt.ItemFlag.ItemIsUserCheckable)
                    item.setCheckState(Qt.CheckState.Unchecked)
                    
                    if status == '1':
                        item.setCheckState(Qt.CheckState.Checked)
                    else:
                        pass

                    self.listTasks.addItem(item)
                    self.editProgress()
        self.listTasks.blockSignals(False)
        self.editProgress()

    def checkerSpinValue(self, value):
        if self.sender() == self.sp_month:
            self.month = value
        elif self.sender() == self.sp_year:
            self.year = value
        self.editing_text = None
        self.calenda()
        self.loadTasks()

    def changeColor(self, theme):
        app = QApplication.instance()
        app.setStyle("Fusion")
        app.setStyleSheet(DARK_QSS if theme == "Темная" else LIGHT_QSS)
    def setupLayouts(self):
        self.first_root = QHBoxLayout()
        self.first_root.addWidget(self.sp_year)
        self.first_root.addWidget(self.sp_month)

        self.second_root = QGridLayout()

        self.third_root = QVBoxLayout()
        self.third_root.addLayout(self.first_root)
        self.third_root.addLayout(self.second_root)
        self.third_root.addWidget(self.holidayLabel)
        self.third_root.addWidget(self.listTasks)
        self.third_root.addWidget(self.progress)
        self.third_root.addWidget(self.editPlace)
        self.third_root.addWidget(self.saveBtn)
        self.third_root.addWidget(self.editBtn)
        self.third_root.addWidget(self.delBtn)



        self.tab1 = QWidget()
        self.tab1.setLayout(self.third_root)
        self.tab2 = SecondTab()
        self.tabs = QTabWidget()
        self.tabs.addTab(self.tab1, "Календарь")
        self.tabs.addTab(self.tab2, "Настройки")
        self.setCentralWidget(self.tabs)

        self.tab2.theme_change.connect(self.changeColor)
        self.changeColor('Светлая')


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = CounterWindow()
    w.show()
    sys.exit(app.exec())