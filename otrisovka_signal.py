import sys
import calendar
import csv
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QApplication, QHBoxLayout, QLabel, QPushButton,
    QVBoxLayout, QWidget, QSpinBox, QGridLayout, QListWidget, QTextEdit
)
import os

class CounterWindow(QWidget):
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
                csv.writer(f).writerow(["дата", "текст"])

    def calenda(self):
    # ===================================================
    # цикл для освобождения оперативки , после переключени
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

    def componentsINIT(self):
        self.listTasks = QListWidget()

        self.editPlace = QTextEdit()

        self.saveBtn = QPushButton('Сохранить')
        self.saveBtn.clicked.connect(self.saving)

        self.editBtn = QPushButton('Редактировать')
        self.editBtn.clicked.connect(self.editing)

        self.delBtn = QPushButton('Удалить задачу')
        self.delBtn.clicked.connect(self.deleting)

    def deleting(self):
        current_item = self.listTasks.currentItem().text()
        date = f"{self.day}.{self.month}.{self.year}"
        with open("output.csv", "r", encoding="utf-8-sig", newline="") as f:
            rows = list(csv.reader(f))
        for row in rows:
            if row == [date, current_item]:
                rows.remove(row)
                break
        with open("output.csv", "w", encoding="utf-8-sig", newline="") as f:
            csv.writer(f).writerows(rows)
        self.editing_text = None
        self.loadTasks()
    
    def saving(self):
        self.text = self.editPlace.toPlainText().strip()
        if not self.text:
            return
        date = f"{self.day}.{self.month}.{self.year}"

        if self.editing_text is not None:
            with open("output.csv", "r", encoding="utf-8-sig", newline="") as f:
                rows = list(csv.reader(f))
            for row in rows:
                if row == [date, self.editing_text]:
                    row[1] = self.text
                    break
            with open("output.csv", "w", encoding="utf-8-sig", newline="") as f:
                csv.writer(f).writerows(rows)
            self.editing_text = None
        else:
            with open("output.csv", "a", encoding="utf-8-sig", newline="") as f:
                csv.writer(f).writerow([date, self.text])

        self.editPlace.clear()
        self.loadTasks()

    def editing(self):
        current_item = self.listTasks.currentItem()
        if not current_item:
            return
        self.editing_text = current_item.text()
        self.editPlace.setText(self.editing_text)

    def loadTasks(self):
        self.listTasks.clear()
        target_date = f"{self.day}.{self.month}.{self.year}"
        with open("output.csv", "r", encoding="utf-8-sig", newline="") as f:
            for date, text in csv.reader(f):
                if date == target_date:
                    self.listTasks.addItem(text)

    def checkerSpinValue(self, value):
        if self.sender() == self.sp_month:
            self.month = value
        elif self.sender() == self.sp_year:
            self.year = value
        self.editing_text = None
        self.calenda()
        self.loadTasks()

    def setupLayouts(self):
        self.first_root = QHBoxLayout()
        self.first_root.addWidget(self.sp_year)
        self.first_root.addWidget(self.sp_month)

        self.second_root = QGridLayout()

        self.third_root = QVBoxLayout()
        self.third_root.addLayout(self.first_root)
        self.third_root.addLayout(self.second_root)
        self.third_root.addWidget(self.listTasks)
        self.third_root.addWidget(self.editPlace)
        self.third_root.addWidget(self.saveBtn)
        self.third_root.addWidget(self.editBtn)
        self.third_root.addWidget(self.delBtn)

        self.setLayout(self.third_root)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = CounterWindow()
    w.show()
    sys.exit(app.exec())
