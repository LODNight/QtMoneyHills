from PyQt6.QtWidgets import QMainWindow, QApplication, QListWidgetItem, QListWidget, QFrame, QHBoxLayout, QVBoxLayout, QLabel, QMessageBox
from PyQt6.QtCore import Qt
from PyQt6.uic import loadUi
import sys
import json

class MainApp(QMainWindow):
    def __init__(self):
        super().__init__()
        loadUi("ui\home.ui", self)

        # Chuyển stackedWidget 
        self.btn_home.clicked.connect(self.to_home)
        self.btn_history.clicked.connect(self.to_history)
        self.btn_infor.clicked.connect(self.to_infor)
        self.btn_nap.clicked.connect(self.gotoNapTien)
        
        self.showAccount()
        self.load_transaction()

    def showAccount(self):
        account = self.loadAccount()
        self.label_soDu.setText(f"{account[0]['balance']:,.0f} VNĐ")

    def loadAccount(self):
        with open("data/account.json", 'r', encoding='utf-8') as file:
            data = json.load(file)
            return data

    def load_transaction(self):
        data = []
        container = self.scrollAreaWidgetContents
        layout = container.layout() 

        if layout is None:
            layout = QVBoxLayout(container)
            layout.setSpacing(10)
            layout.setContentsMargins(0, 0, 0, 0)

        with open("data/transaction.json", 'r', encoding='utf-8') as file:
            data = json.load(file)

        for tx in data:
            item_widget = self.create_transaction_item(
                tx["name"],
                tx["time"],
                tx["amount"]
            )
            layout.addWidget(item_widget)

        layout.addStretch()

    def create_transaction_item(self, name, time, amount):
        frame = QFrame()
        frame.setStyleSheet("""
            QFrame {
                background: rgb(62,62,62);
                border-radius: 10px;
            }
        """)

        main_layout = QHBoxLayout(frame)
        main_layout.setContentsMargins(10, 10, 10, 10)

        # Icon
        icon = QLabel("💰")

        # Text layout
        text_layout = QVBoxLayout()
        title = QLabel(f"Nhận tiền từ {name}")
        time_label = QLabel(time)
        account = QLabel("Số dư ví: ******")

        text_layout.addWidget(title)
        text_layout.addWidget(time_label)
        text_layout.addWidget(account)

        # Amount
        amount_label = QLabel(f"+{amount:,}đ")
        amount_label.setStyleSheet("color: green; font-weight: bold;")

        main_layout.addWidget(icon)
        main_layout.addLayout(text_layout)
        main_layout.addStretch()
        main_layout.addWidget(amount_label)

        return frame

    def to_home(self):
        self.stackedWidget.setCurrentIndex(0)
    
    def to_history(self):
        self.stackedWidget.setCurrentIndex(1)
    
    def to_infor(self):
        self.stackedWidget.setCurrentIndex(2)

    # def to_settings(self):
    #     self.stackedWidget.setCurrentIndex(3)

    def gotoNapTien(self):
        self.app2 = NapTien()
        self.app2.show()
        self.close()

    # def gotoRutTien(self):
    #     self.app3 = RutTien()
    #     self.app3.show()
    #     self.close()


class NapTien(QMainWindow):
    def __init__(self):
        super().__init__()
        loadUi("ui/naptien.ui", self)

        self.btn_back.clicked.connect(self.back)
        self.btn_save.clicked.connect(self.napTien)

        self.showAccount()

    def showAccount(self):
        account = self.loadAccount()
        self.label_money.setText(f"{account[0]['balance']:,.0f} VNĐ")

    def loadAccount(self):
        with open("data/account.json", 'r', encoding='utf-8') as file:
            data = json.load(file)
        return data
            

    def napTien(self):
        amount = self.line_napTien.text()
        if not amount:
            return

        account = self.loadAccount()
        account[0]['balance'] += amount

        with open("data/account.json", 'w', encoding='utf-8') as file:
            json.dump(account, file, ensure_ascii=False, indent=4)

        self.showAccount()

        self.back()

    def back(self):
        self.app2 = MainApp()
        self.app2.show()
        self.close()

app = QApplication(sys.argv)
window = MainApp()
window.show()
app.exec()