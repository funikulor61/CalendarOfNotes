import sys
import calendar
import csv
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QApplication, QHBoxLayout, QLabel, QPushButton,
    QVBoxLayout, QWidget, QSpinBox, QGridLayout, QListWidgetItem, QListWidget,QTextEdit,QTabWidget, QLineEdit, QMainWindow,QProgressBar
)
import os
from PyQt6.QtWidgets import QMessageBox, QFileDialog, QInputDialog


# 1. Отдельный класс для второй вкладки
class SecondTab(QWidget):

    def __init__(self):
        super().__init__()
        layout = QVBoxLayout()
        layout.addWidget(QLabel("Это интерфейс второй вкладки"))
        layout.addWidget(QLineEdit())
        layout.addWidget(QPushButton("Сохранить"))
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
                row[2] == status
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


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = CounterWindow()
    w.show()
    sys.exit(app.exec())
