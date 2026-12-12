import sys
import calendar
import csv
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtWidgets import (
    QApplication, QHBoxLayout, QLabel, QPushButton,
<<<<<<< HEAD
    QVBoxLayout, QWidget, QSpinBox, QGridLayout, QListWidgetItem, QListWidget,QTextEdit,QTabWidget, QLineEdit, QMainWindow,QProgressBar, QComboBox
)
import os
from PyQt6.QtWidgets import QMessageBox, QFileDialog, QInputDialog, QApplication
from PyQt6.QtGui import QPalette, QColor

# ============================== ТЕМЫ ==============================

DARK_QSS = """
QWidget {
    background-color: #1e1f27;
    color: #e8eaf0;
    font-size: 13px;
}

QLabel {
    background: transparent;
}

/* ---------- Вкладки ---------- */
QTabWidget::pane {
    border: 1px solid #333642;
    border-radius: 10px;
    background: #1e1f27;
    top: -1px;
}

QTabBar::tab {
    background: #262833;
    color: #9aa1b5;
    padding: 8px 24px;
    margin-right: 4px;
    border: 1px solid #333642;
    border-bottom: none;
    border-top-left-radius: 8px;
    border-top-right-radius: 8px;
}

QTabBar::tab:selected {
    background: #2f3240;
    color: #7aa2f7;
    font-weight: 600;
}

QTabBar::tab:hover:!selected {
    background: #2b2d38;
}

/* ---------- Кнопки ---------- */
QPushButton {
    background-color: #2e313d;
    color: #e8eaf0;
    border: 1px solid #3d4050;
    border-radius: 8px;
    padding: 7px 14px;
}

QPushButton:hover {
    background-color: #3a3e4e;
    border-color: #555a70;
}

QPushButton:pressed {
    background-color: #262932;
}

QPushButton:checked {
    background-color: #7aa2f7;
    color: #17181f;
    border-color: #7aa2f7;
    font-weight: 600;
}

QPushButton:disabled {
    background-color: #26272f;
    color: #6b7080;
    border-color: #333642;
}

/* Акцентная кнопка (Сохранить) */
QPushButton#primaryBtn {
    background-color: #7aa2f7;
    color: #17181f;
    border: none;
    font-weight: 600;
}

QPushButton#primaryBtn:hover {
    background-color: #89b4fa;
}

QPushButton#primaryBtn:pressed {
    background-color: #6a90e0;
}

/* ---------- Поля ввода ---------- */
QTextEdit, QLineEdit, QSpinBox, QComboBox {
    background-color: #262833;
    color: #e8eaf0;
    border: 1px solid #3d4050;
    border-radius: 8px;
    padding: 5px 8px;
    selection-background-color: #7aa2f7;
    selection-color: #17181f;
}

QTextEdit:focus, QLineEdit:focus, QSpinBox:focus, QComboBox:focus {
    border: 1px solid #7aa2f7;
}

QComboBox QAbstractItemView {
    background-color: #262833;
    color: #e8eaf0;
    border: 1px solid #3d4050;
    border-radius: 8px;
    selection-background-color: #7aa2f7;
    selection-color: #17181f;
    outline: none;
}

/* Стрелки спиннеров и комбобокса (чистый QSS, без palette) */
QSpinBox::up-button {
    subcontrol-origin: border;
    subcontrol-position: top right;
    width: 20px;
    background: transparent;
    border: none;
}

QSpinBox::down-button {
    subcontrol-origin: border;
    subcontrol-position: bottom right;
    width: 20px;
    background: transparent;
    border: none;
}

QSpinBox::up-button:hover, QSpinBox::down-button:hover {
    background: #2e3140;
}

QSpinBox::up-arrow {
    width: 9px;
    height: 7px;
    background-color: #aeb4c6;
    border-radius: 2px;
}

QSpinBox::down-arrow {
    width: 9px;
    height: 7px;
    background-color: #aeb4c6;
    border-radius: 2px;
}

QComboBox::drop-down {
    border: none;
    width: 24px;
    background: transparent;
}

QComboBox::down-arrow {
    width: 10px;
    height: 8px;
    background-color: #aeb4c6;
    border-radius: 2px;
}

QComboBox::down-arrow:hover {
    background-color: #7aa2f7;
}

/* ---------- Список задач ---------- */
QListWidget {
    background-color: #262833;
    border: 1px solid #3d4050;
    border-radius: 10px;
    padding: 4px;
    outline: none;
}

QListWidget::item {
    padding: 6px 10px;
    border-radius: 6px;
}

QListWidget::item:hover {
    background-color: #2e3140;
}

QListWidget::item:selected {
    background-color: #3a415a;
    color: #e8eaf0;
}

/* Галочки задач (вместо palette) */
QListWidget::indicator {
    width: 17px;
    height: 17px;
    border: 2px solid #555a70;
    border-radius: 5px;
    background: #262833;
    margin-right: 8px;
}

QListWidget::indicator:hover {
    border-color: #7aa2f7;
}

QListWidget::indicator:checked {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                      stop:0 #89b4fa, stop:1 #6a90e0);
    border-color: #7aa2f7;
}

/* ---------- Прогресс-бар ---------- */
QProgressBar {
    background-color: #262833;
    border: 1px solid #3d4050;
    border-radius: 9px;
    min-height: 18px;
    text-align: center;
    color: #e8eaf0;
}

QProgressBar::chunk {
    background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                      stop:0 #7aa2f7, stop:1 #9ece6a);
    border-radius: 8px;
    margin: 1px;
}

/* ---------- Скроллбары ---------- */
QScrollBar:vertical {
    background: transparent;
    width: 10px;
    margin: 2px;
}

QScrollBar::handle:vertical {
    background: #3d4050;
    border-radius: 4px;
    min-height: 30px;
}

QScrollBar::handle:vertical:hover {
    background: #555a70;
}

QScrollBar:horizontal {
    background: transparent;
    height: 10px;
    margin: 2px;
}

QScrollBar::handle:horizontal {
    background: #3d4050;
    border-radius: 4px;
    min-width: 30px;
}

QScrollBar::handle:horizontal:hover {
    background: #555a70;
}

QScrollBar::add-line, QScrollBar::sub-line,
QScrollBar::add-page, QScrollBar::sub-page {
    background: none;
    height: 0px;
    width: 0px;
}

QToolTip {
    background-color: #2e313d;
    color: #e8eaf0;
    border: 1px solid #3d4050;
    padding: 4px 6px;
    border-radius: 6px;
}
"""

LIGHT_QSS = """
QWidget {
    background-color: #f2f4fa;
    color: #23283a;
    font-size: 13px;
}

QLabel {
    background: transparent;
}

/* ---------- Вкладки ---------- */
QTabWidget::pane {
    border: 1px solid #dde1ee;
    border-radius: 10px;
    background: #f7f8fd;
    top: -1px;
}

QTabBar::tab {
    background: #e7eaf4;
    color: #6a7186;
    padding: 8px 24px;
    margin-right: 4px;
    border: 1px solid #dde1ee;
    border-bottom: none;
    border-top-left-radius: 8px;
    border-top-right-radius: 8px;
}

QTabBar::tab:selected {
    background: #ffffff;
    color: #4f7cff;
    font-weight: 600;
    border-color: #c3cbf5;
}

QTabBar::tab:hover:!selected {
    background: #eef0f9;
}

/* ---------- Кнопки ---------- */
QPushButton {
    background-color: #ffffff;
    color: #23283a;
    border: 1px solid #d4d9e8;
    border-radius: 8px;
    padding: 7px 14px;
}

QPushButton:hover {
    background-color: #f2f6ff;
    border-color: #4f7cff;
    color: #3d6ae6;
}

QPushButton:pressed {
    background-color: #e4ebff;
}

QPushButton:checked {
    background-color: #4f7cff;
    color: #ffffff;
    border-color: #4f7cff;
    font-weight: 600;
}

QPushButton:disabled {
    background-color: #eceef5;
    color: #9aa1b5;
    border-color: #dde1ee;
}

/* Акцентная кнопка (Сохранить) */
QPushButton#primaryBtn {
    background-color: #4f7cff;
    color: #ffffff;
    border: none;
    font-weight: 600;
}

QPushButton#primaryBtn:hover {
    background-color: #3d6ae6;
}

QPushButton#primaryBtn:pressed {
    background-color: #3159c9;
}

/* ---------- Поля ввода ---------- */
QTextEdit, QLineEdit, QSpinBox, QComboBox {
    background-color: #ffffff;
    color: #23283a;
    border: 1px solid #d4d9e8;
    border-radius: 8px;
    padding: 5px 8px;
    selection-background-color: #4f7cff;
    selection-color: #ffffff;
}

QTextEdit:focus, QLineEdit:focus, QSpinBox:focus, QComboBox:focus {
    border: 1px solid #4f7cff;
}

QComboBox QAbstractItemView {
    background-color: #ffffff;
    color: #23283a;
    border: 1px solid #d4d9e8;
    border-radius: 8px;
    selection-background-color: #4f7cff;
    selection-color: #ffffff;
    outline: none;
}

/* Стрелки спиннеров и комбобокса (чистый QSS, без palette) */
QSpinBox::up-button {
    subcontrol-origin: border;
    subcontrol-position: top right;
    width: 20px;
    background: transparent;
    border: none;
}

QSpinBox::down-button {
    subcontrol-origin: border;
    subcontrol-position: bottom right;
    width: 20px;
    background: transparent;
    border: none;
}

QSpinBox::up-button:hover, QSpinBox::down-button:hover {
    background: #f0f4ff;
}

QSpinBox::up-arrow {
    width: 9px;
    height: 7px;
    background-color: #7c86a2;
    border-radius: 2px;
}

QSpinBox::down-arrow {
    width: 9px;
    height: 7px;
    background-color: #7c86a2;
    border-radius: 2px;
}

QComboBox::drop-down {
    border: none;
    width: 24px;
    background: transparent;
}

QComboBox::down-arrow {
    width: 10px;
    height: 8px;
    background-color: #7c86a2;
    border-radius: 2px;
}

QComboBox::down-arrow:hover {
    background-color: #4f7cff;
}

/* ---------- Список задач ---------- */
QListWidget {
    background-color: #ffffff;
    border: 1px solid #d4d9e8;
    border-radius: 10px;
    padding: 4px;
    outline: none;
}

QListWidget::item {
    padding: 6px 10px;
    border-radius: 6px;
}

QListWidget::item:hover {
    background-color: #f0f4ff;
}

QListWidget::item:selected {
    background-color: #e0e9ff;
    color: #23283a;
}

/* Галочки задач (вместо palette) */
QListWidget::indicator {
    width: 17px;
    height: 17px;
    border: 2px solid #b9c1d6;
    border-radius: 5px;
    background: #ffffff;
    margin-right: 8px;
}

QListWidget::indicator:hover {
    border-color: #4f7cff;
}

QListWidget::indicator:checked {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                      stop:0 #4f7cff, stop:1 #3159c9);
    border-color: #4f7cff;
}

/* ---------- Прогресс-бар ---------- */
QProgressBar {
    background-color: #e7eaf4;
    border: 1px solid #d4d9e8;
    border-radius: 9px;
    min-height: 18px;
    text-align: center;
    color: #23283a;
}

QProgressBar::chunk {
    background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                      stop:0 #4f7cff, stop:1 #37d67a);
    border-radius: 8px;
    margin: 1px;
}

/* ---------- Скроллбары ---------- */
QScrollBar:vertical {
    background: transparent;
    width: 10px;
    margin: 2px;
}

QScrollBar::handle:vertical {
    background: #c9cfdf;
    border-radius: 4px;
    min-height: 30px;
}

QScrollBar::handle:vertical:hover {
    background: #aab3c9;
}

QScrollBar:horizontal {
    background: transparent;
    height: 10px;
    margin: 2px;
}

QScrollBar::handle:horizontal {
    background: #c9cfdf;
    border-radius: 4px;
    min-width: 30px;
}

QScrollBar::handle:horizontal:hover {
    background: #aab3c9;
}

QScrollBar::add-line, QScrollBar::sub-line,
QScrollBar::add-page, QScrollBar::sub-page {
    background: none;
    height: 0px;
    width: 0px;
}

QToolTip {
    background-color: #ffffff;
    color: #23283a;
    border: 1px solid #d4d9e8;
    padding: 4px 6px;
    border-radius: 6px;
}
"""
class SecondTab(QWidget):
    theme_change = pyqtSignal(str)
=======
    QVBoxLayout, QWidget, QSpinBox, QGridLayout, QListWidgetItem, QListWidget,QTextEdit,QTabWidget, QLineEdit, QMainWindow,QProgressBar
)
import os
from PyQt6.QtWidgets import QMessageBox, QFileDialog, QInputDialog


# 1. Отдельный класс для второй вкладки
class SecondTab(QWidget):

>>>>>>> 1f21c9375f26583fc1a4efa9800f8936d02a4da6
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout()
        layout.addWidget(QLabel("Это интерфейс второй вкладки"))
<<<<<<< HEAD

        self.combo = QComboBox()
        self.combo.addItems(['Светлая', 'Темная'])
        self.combo.currentTextChanged.connect(self.theme_change.emit)

        layout.addWidget(self.combo)
=======
        layout.addWidget(QLineEdit())
        layout.addWidget(QPushButton("Сохранить"))
>>>>>>> 1f21c9375f26583fc1a4efa9800f8936d02a4da6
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
<<<<<<< HEAD
                row[2] = status
=======
                row[2] == status
>>>>>>> 1f21c9375f26583fc1a4efa9800f8936d02a4da6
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
<<<<<<< HEAD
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
=======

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
>>>>>>> 1f21c9375f26583fc1a4efa9800f8936d02a4da6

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
<<<<<<< HEAD
                    
                    if status == '1':
                        item.setCheckState(Qt.CheckState.Checked)
                    else:
                        pass

=======
>>>>>>> 1f21c9375f26583fc1a4efa9800f8936d02a4da6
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
<<<<<<< HEAD

        self.tab2.theme_change.connect(self.changeColor)
        self.changeColor('Светлая')
=======
>>>>>>> 1f21c9375f26583fc1a4efa9800f8936d02a4da6


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = CounterWindow()
    w.show()
    sys.exit(app.exec())