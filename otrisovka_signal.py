import sys
import calendar
import csv
<<<<<<< HEAD
from PyQt6.QtGui import QIcon
=======
>>>>>>> 2f0109b25dfb5abcadc5000f3a3654e7e8b74474
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtWidgets import (
    QApplication, QHBoxLayout, QLabel, QPushButton,
    QVBoxLayout, QWidget, QSpinBox, QGridLayout, QListWidgetItem, QListWidget,QTextEdit,QTabWidget, QLineEdit, QMainWindow,QProgressBar, QComboBox
)
import os
from PyQt6.QtWidgets import QMessageBox, QFileDialog, QInputDialog, QApplication
from PyQt6.QtGui import QPalette, QColor

# ============================== ТЕМЫ ==============================

DARK_THEME = {
    "bg": "#1e1f27",
    "pane_bg": "#1e1f27",
    "surface": "#262833",
    "surface_alt": "#2e313d",
    "surface_hover": "#2e3140",
    "tab_bg": "#262833",
    "tab_selected": "#2f3240",
    "tab_hover": "#2b2d38",
    "tab_selected_border": "#333642",
    "btn_hover": "#3a3e4e",
    "btn_hover_border": "#555a70",
    "btn_pressed": "#262932",
    "btn_disabled_bg": "#26272f",
    "btn_disabled_fg": "#6b7080",
    "item_selected": "#3a415a",
    "text": "#e8eaf0",
    "text_muted": "#9aa1b5",
    "border": "#3d4050",
    "border_soft": "#333642",
    "accent": "#7aa2f7",
    "accent_hover": "#89b4fa",
    "accent_pressed": "#6a90e0",
    "accent_fg": "#17181f",
    "progress_end": "#9ece6a",
    "indicator_border": "#555a70",
    "arrow": "#aeb4c6",
    "scroll": "#3d4050",
    "scroll_hover": "#555a70",
}

LIGHT_THEME = {
    "bg": "#f2f4fa",
    "pane_bg": "#f7f8fd",
    "surface": "#ffffff",
    "surface_alt": "#ffffff",
    "surface_hover": "#f0f4ff",
    "tab_bg": "#e7eaf4",
    "tab_selected": "#ffffff",
    "tab_hover": "#eef0f9",
    "tab_selected_border": "#c3cbf5",
    "btn_hover": "#f2f6ff",
    "btn_hover_border": "#4f7cff",
    "btn_pressed": "#e4ebff",
    "btn_disabled_bg": "#eceef5",
    "btn_disabled_fg": "#9aa1b5",
    "item_selected": "#e0e9ff",
    "text": "#23283a",
    "text_muted": "#6a7186",
    "border": "#d4d9e8",
    "border_soft": "#dde1ee",
    "accent": "#4f7cff",
    "accent_hover": "#3d6ae6",
    "accent_pressed": "#3159c9",
    "accent_fg": "#ffffff",
    "progress_end": "#37d67a",
    "indicator_border": "#b9c1d6",
    "arrow": "#7c86a2",
    "scroll": "#c9cfdf",
    "scroll_hover": "#aab3c9",
}
BASE_QSS = """
QWidget {{ background-color: {bg}; color: {text}; font-size: 13px; }}
QLabel {{ background: transparent; }}

QTabWidget::pane {{ border: 1px solid {border_soft}; border-radius: 10px; background: {pane_bg}; top: -1px; }}
QTabBar::tab {{ background: {tab_bg}; color: {text_muted}; padding: 8px 24px; margin-right: 4px; border: 1px solid {border_soft}; border-bottom: none; border-top-left-radius: 8px; border-top-right-radius: 8px; }}
QTabBar::tab:selected {{ background: {tab_selected}; color: {accent}; font-weight: 600; border-color: {tab_selected_border}; }}
QTabBar::tab:hover:!selected {{ background: {tab_hover}; }}

QPushButton {{ background-color: {surface_alt}; color: {text}; border: 1px solid {border}; border-radius: 8px; padding: 7px 14px; }}
QPushButton:hover {{ background-color: {btn_hover}; border-color: {btn_hover_border}; color: {accent_hover}; }}
QPushButton:pressed {{ background-color: {btn_pressed}; }}
QPushButton:checked {{ background-color: {accent}; color: {accent_fg}; border-color: {accent}; font-weight: 600; }}
QPushButton:disabled {{ background-color: {btn_disabled_bg}; color: {btn_disabled_fg}; border-color: {border_soft}; }}

QPushButton#primaryBtn {{ background-color: {accent}; color: {accent_fg}; border: none; font-weight: 600; }}
QPushButton#primaryBtn:hover {{ background-color: {accent_hover}; }}
QPushButton#primaryBtn:pressed {{ background-color: {accent_pressed}; }}

QTextEdit, QLineEdit, QSpinBox, QComboBox {{ background-color: {surface}; color: {text}; border: 1px solid {border}; border-radius: 8px; padding: 5px 8px; selection-background-color: {accent}; selection-color: {accent_fg}; }}
QTextEdit:focus, QLineEdit:focus, QSpinBox:focus, QComboBox:focus {{ border: 1px solid {accent}; }}
QComboBox QAbstractItemView {{ background-color: {surface}; color: {text}; border: 1px solid {border}; border-radius: 8px; selection-background-color: {accent}; selection-color: {accent_fg}; outline: none; }}

QSpinBox::up-button, QSpinBox::down-button {{ width: 20px; background: transparent; border: none; }}
QSpinBox::up-button {{ subcontrol-origin: border; subcontrol-position: top right; }}
QSpinBox::down-button {{ subcontrol-origin: border; subcontrol-position: bottom right; }}
QSpinBox::up-button:hover, QSpinBox::down-button:hover {{ background: {surface_hover}; }}
QSpinBox::up-arrow, QSpinBox::down-arrow {{ width: 9px; height: 7px; background-color: {arrow}; border-radius: 2px; }}
QComboBox::drop-down {{ border: none; width: 24px; background: transparent; }}
QComboBox::down-arrow {{ width: 10px; height: 8px; background-color: {arrow}; border-radius: 2px; }}
QComboBox::down-arrow:hover {{ background-color: {accent}; }}

QListWidget {{ background-color: {surface}; border: 1px solid {border}; border-radius: 10px; padding: 4px; outline: none; }}
QListWidget::item {{ padding: 6px 10px; border-radius: 6px; }}
QListWidget::item:hover {{ background-color: {surface_hover}; }}
QListWidget::item:selected {{ background-color: {item_selected}; color: {text}; }}

QListWidget::indicator {{ width: 17px; height: 17px; border: 2px solid {indicator_border}; border-radius: 5px; background: {surface}; margin-right: 8px; }}
QListWidget::indicator:hover {{ border-color: {accent}; }}
QListWidget::indicator:checked {{ background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 {accent_hover}, stop:1 {accent_pressed}); border-color: {accent}; }}

QProgressBar {{ background-color: {tab_bg}; border: 1px solid {border}; border-radius: 9px; min-height: 18px; text-align: center; color: {text}; }}
QProgressBar::chunk {{ background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 {accent}, stop:1 {progress_end}); border-radius: 8px; margin: 1px; }}

QScrollBar:vertical {{ background: transparent; width: 10px; margin: 2px; }}
QScrollBar::handle:vertical {{ background: {scroll}; border-radius: 4px; min-height: 30px; }}
QScrollBar::handle:vertical:hover {{ background: {scroll_hover}; }}
QScrollBar:horizontal {{ background: transparent; height: 10px; margin: 2px; }}
QScrollBar::handle:horizontal {{ background: {scroll}; border-radius: 4px; min-width: 30px; }}
QScrollBar::handle:horizontal:hover {{ background: {scroll_hover}; }}
QScrollBar::add-line, QScrollBar::sub-line, QScrollBar::add-page, QScrollBar::sub-page {{ background: none; height: 0px; width: 0px; }}

QToolTip {{ background-color: {surface_alt}; color: {text}; border: 1px solid {border}; padding: 4px 6px; border-radius: 6px; }}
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
            self.second_root.addWidget(lbl, 0, col)

        for row, week in enumerate(calendar.monthcalendar(self.year, self.month), start=1):
            for col, day in enumerate(week):
                if day != 0:
                    btnDays = QPushButton(str(day))
                    btnDays.setCheckable(True)
                    btnDays.setChecked(day == self.day)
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
        self.listTasks = QListWidget()  
        self.listTasks.itemChanged.connect(self.saveEditProgress)      

        self.editPlace = QTextEdit()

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
        date = f"{self.day}.{self.month}.{self.year}"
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
                    if len(row) >= 2 and row[0] == date and row[1] == self.editing_text:            #посмотреть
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
<<<<<<< HEAD

=======
>>>>>>> 2f0109b25dfb5abcadc5000f3a3654e7e8b74474
    def setupLayouts(self):
        self.first_root = QHBoxLayout()
        self.first_root.addWidget(self.sp_year)
        self.first_root.addWidget(self.sp_month)

        self.second_root = QGridLayout()

        self.third_root = QVBoxLayout()
        self.third_root.addLayout(self.first_root)
        self.third_root.addLayout(self.second_root)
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