# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'home.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QFrame, QHBoxLayout, QLabel,
    QMainWindow, QPushButton, QScrollArea, QSizePolicy,
    QStackedWidget, QStatusBar, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(625, 674)
        MainWindow.setMinimumSize(QSize(475, 0))
        MainWindow.setMaximumSize(QSize(16777215, 674))
        MainWindow.setStyleSheet(u"QMainWindow, QWidget{\n"
" 	background-color: rgb(37, 37, 37);\n"
"	color: white\n"
"}\n"
"\n"
"#frame_footer{\n"
"	background-color: rgb(47, 47, 47);\n"
"	border-radius: 7px;\n"
"}\n"
"\n"
"#frame_footer QPushButton, #btn_chuyenTien{\n"
"	border-radius: 10px\n"
"}\n"
"\n"
"#frame_footer QPushButton:hover{\n"
"	background-color: rgb(97, 97, 97);\n"
"}\n"
"\n"
" #frame_footer QPushButton:pressed{\n"
"	background-color: rgb(129, 129, 129);\n"
"}\n"
"")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout_3 = QVBoxLayout(self.centralwidget)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.stackedWidget = QStackedWidget(self.centralwidget)
        self.stackedWidget.setObjectName(u"stackedWidget")
        self.page_home = QWidget()
        self.page_home.setObjectName(u"page_home")
        self.page_home.setStyleSheet(u"\n"
"QFrame, #btn_chuyenTien {	\n"
"	background-color: rgb(47, 47, 47);\n"
"	border-radius: 7px\n"
"}\n"
"\n"
"QPushButton, #btn_chuyenTien{\n"
"	border-radius: 10px\n"
"}\n"
"\n"
"#btn_chuyenTien:hover{\n"
"	background-color: rgb(97, 97, 97);\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"	background-color: rgb(97, 97, 97);\n"
"}\n"
"\n"
"#btn_chuyenTien:pressed{\n"
"	background-color: rgb(129, 129, 129);\n"
"}\n"
" QPushButton:pressed{\n"
"	background-color: rgb(129, 129, 129);\n"
"}\n"
"\n"
"#label_soDu_title{\n"
"	color: rgb(220, 220, 220)\n"
"}")
        self.verticalLayout = QVBoxLayout(self.page_home)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.label_2 = QLabel(self.page_home)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setMaximumSize(QSize(16777215, 80))
        font = QFont()
        font.setPointSize(20)
        font.setBold(True)
        self.label_2.setFont(font)
        self.label_2.setAlignment(Qt.AlignCenter)

        self.verticalLayout.addWidget(self.label_2)

        self.frame_4 = QFrame(self.page_home)
        self.frame_4.setObjectName(u"frame_4")
        self.frame_4.setMinimumSize(QSize(0, 120))
        self.frame_4.setMaximumSize(QSize(16777215, 80))
        self.frame_4.setFrameShape(QFrame.StyledPanel)
        self.frame_4.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_7 = QHBoxLayout(self.frame_4)
        self.horizontalLayout_7.setSpacing(3)
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.btn_nap = QPushButton(self.frame_4)
        self.btn_nap.setObjectName(u"btn_nap")
        self.btn_nap.setMinimumSize(QSize(0, 50))

        self.horizontalLayout_7.addWidget(self.btn_nap)

        self.btn_rut = QPushButton(self.frame_4)
        self.btn_rut.setObjectName(u"btn_rut")
        self.btn_rut.setMinimumSize(QSize(0, 50))

        self.horizontalLayout_7.addWidget(self.btn_rut)

        self.btn_QRThanhToan = QPushButton(self.frame_4)
        self.btn_QRThanhToan.setObjectName(u"btn_QRThanhToan")
        self.btn_QRThanhToan.setMinimumSize(QSize(0, 50))

        self.horizontalLayout_7.addWidget(self.btn_QRThanhToan)

        self.btn_QRNhan = QPushButton(self.frame_4)
        self.btn_QRNhan.setObjectName(u"btn_QRNhan")
        self.btn_QRNhan.setMinimumSize(QSize(0, 50))

        self.horizontalLayout_7.addWidget(self.btn_QRNhan)


        self.verticalLayout.addWidget(self.frame_4)

        self.frame = QFrame(self.page_home)
        self.frame.setObjectName(u"frame")
        self.frame.setMaximumSize(QSize(16777215, 80))
        self.frame.setFrameShape(QFrame.StyledPanel)
        self.frame.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_2 = QHBoxLayout(self.frame)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.label = QLabel(self.frame)
        self.label.setObjectName(u"label")
        self.label.setMinimumSize(QSize(40, 40))
        self.label.setMaximumSize(QSize(60, 60))
        self.label.setPixmap(QPixmap(u"../images/money.png"))
        self.label.setScaledContents(True)

        self.horizontalLayout_2.addWidget(self.label)

        self.verticalLayout_2 = QVBoxLayout()
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(15, -1, -1, -1)
        self.label_soDu_title = QLabel(self.frame)
        self.label_soDu_title.setObjectName(u"label_soDu_title")
        font1 = QFont()
        font1.setItalic(False)
        self.label_soDu_title.setFont(font1)
        self.label_soDu_title.setAlignment(Qt.AlignBottom|Qt.AlignLeading|Qt.AlignLeft)

        self.verticalLayout_2.addWidget(self.label_soDu_title)

        self.label_soDu = QLabel(self.frame)
        self.label_soDu.setObjectName(u"label_soDu")
        font2 = QFont()
        font2.setPointSize(10)
        self.label_soDu.setFont(font2)
        self.label_soDu.setAlignment(Qt.AlignLeading|Qt.AlignLeft|Qt.AlignTop)

        self.verticalLayout_2.addWidget(self.label_soDu)


        self.horizontalLayout_2.addLayout(self.verticalLayout_2)


        self.verticalLayout.addWidget(self.frame)

        self.btn_chuyenTien = QPushButton(self.page_home)
        self.btn_chuyenTien.setObjectName(u"btn_chuyenTien")
        self.btn_chuyenTien.setMinimumSize(QSize(0, 50))
        self.btn_chuyenTien.setMaximumSize(QSize(150, 16777215))

        self.verticalLayout.addWidget(self.btn_chuyenTien)

        self.stackedWidget.addWidget(self.page_home)
        self.page_history = QWidget()
        self.page_history.setObjectName(u"page_history")
        self.page_history.setStyleSheet(u"\n"
"QFrame{	\n"
"	background-color: rgb(47, 47, 47);\n"
"	border-radius: 7px\n"
"}\n"
"\n"
"QPushButton{\n"
"	border-radius: 10px\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"	background-color: rgb(97, 97, 97);\n"
"}\n"
"\n"
" QPushButton:pressed{\n"
"	background-color: rgb(129, 129, 129);\n"
"}\n"
"")
        self.verticalLayout_4 = QVBoxLayout(self.page_history)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.label_3 = QLabel(self.page_history)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setMinimumSize(QSize(0, 40))
        font3 = QFont()
        font3.setPointSize(12)
        font3.setBold(True)
        self.label_3.setFont(font3)
        self.label_3.setMargin(11)

        self.verticalLayout_4.addWidget(self.label_3)

        self.frame_3 = QFrame(self.page_history)
        self.frame_3.setObjectName(u"frame_3")
        self.frame_3.setFrameShape(QFrame.StyledPanel)
        self.frame_3.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_6 = QHBoxLayout(self.frame_3)
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.horizontalLayout_6.setContentsMargins(-1, 5, -1, 5)
        self.btn_history_all = QPushButton(self.frame_3)
        self.btn_history_all.setObjectName(u"btn_history_all")
        self.btn_history_all.setMinimumSize(QSize(0, 40))

        self.horizontalLayout_6.addWidget(self.btn_history_all)

        self.btn_history_muaSam = QPushButton(self.frame_3)
        self.btn_history_muaSam.setObjectName(u"btn_history_muaSam")
        self.btn_history_muaSam.setMinimumSize(QSize(0, 40))

        self.horizontalLayout_6.addWidget(self.btn_history_muaSam)

        self.btn_history_chuyenTien = QPushButton(self.frame_3)
        self.btn_history_chuyenTien.setObjectName(u"btn_history_chuyenTien")
        self.btn_history_chuyenTien.setMinimumSize(QSize(0, 40))

        self.horizontalLayout_6.addWidget(self.btn_history_chuyenTien)

        self.btn_history_nhanTien = QPushButton(self.frame_3)
        self.btn_history_nhanTien.setObjectName(u"btn_history_nhanTien")
        self.btn_history_nhanTien.setMinimumSize(QSize(0, 40))

        self.horizontalLayout_6.addWidget(self.btn_history_nhanTien)


        self.verticalLayout_4.addWidget(self.frame_3)

        self.scroll_history = QScrollArea(self.page_history)
        self.scroll_history.setObjectName(u"scroll_history")
        self.scroll_history.setWidgetResizable(True)
        self.scrollAreaWidgetContents = QWidget()
        self.scrollAreaWidgetContents.setObjectName(u"scrollAreaWidgetContents")
        self.scrollAreaWidgetContents.setGeometry(QRect(0, 0, 581, 426))
        self.scroll_history.setWidget(self.scrollAreaWidgetContents)

        self.verticalLayout_4.addWidget(self.scroll_history)

        self.stackedWidget.addWidget(self.page_history)
        self.page_infor = QWidget()
        self.page_infor.setObjectName(u"page_infor")
        self.page_infor.setStyleSheet(u"\n"
"QFrame {	\n"
"	background-color: rgb(47, 47, 47);\n"
"	border-radius: 7px\n"
"}\n"
"\n"
"#scrollArea_2{\n"
"	background-color: rgb(47, 47, 47);\n"
"}\n"
"\n"
"QPushButton{\n"
"	border-radius: 10px\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"	background-color: rgb(97, 97, 97);\n"
"}\n"
"\n"
"QPushButton:pressed{\n"
"	background-color: rgb(129, 129, 129);\n"
"}\n"
"")
        self.verticalLayout_7 = QVBoxLayout(self.page_infor)
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.frame_2 = QFrame(self.page_infor)
        self.frame_2.setObjectName(u"frame_2")
        self.frame_2.setFrameShape(QFrame.StyledPanel)
        self.frame_2.setFrameShadow(QFrame.Raised)
        self.verticalLayout_6 = QVBoxLayout(self.frame_2)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.horizontalLayout_5 = QHBoxLayout()
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.label_infor_avt = QLabel(self.frame_2)
        self.label_infor_avt.setObjectName(u"label_infor_avt")
        self.label_infor_avt.setMaximumSize(QSize(70, 70))
        self.label_infor_avt.setPixmap(QPixmap(u"../images/avt.jpg"))
        self.label_infor_avt.setScaledContents(True)

        self.horizontalLayout_5.addWidget(self.label_infor_avt)

        self.verticalLayout_5 = QVBoxLayout()
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.label_infor_name = QLabel(self.frame_2)
        self.label_infor_name.setObjectName(u"label_infor_name")

        self.verticalLayout_5.addWidget(self.label_infor_name)

        self.label_infor_stk = QLabel(self.frame_2)
        self.label_infor_stk.setObjectName(u"label_infor_stk")

        self.verticalLayout_5.addWidget(self.label_infor_stk)


        self.horizontalLayout_5.addLayout(self.verticalLayout_5)


        self.verticalLayout_6.addLayout(self.horizontalLayout_5)

        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.btn_infro_baoMat = QPushButton(self.frame_2)
        self.btn_infro_baoMat.setObjectName(u"btn_infro_baoMat")
        self.btn_infro_baoMat.setMinimumSize(QSize(0, 40))

        self.horizontalLayout_4.addWidget(self.btn_infro_baoMat)

        self.btn_infor_nguonTien = QPushButton(self.frame_2)
        self.btn_infor_nguonTien.setObjectName(u"btn_infor_nguonTien")
        self.btn_infor_nguonTien.setMinimumSize(QSize(0, 40))

        self.horizontalLayout_4.addWidget(self.btn_infor_nguonTien)

        self.btn_infor_caiDat = QPushButton(self.frame_2)
        self.btn_infor_caiDat.setObjectName(u"btn_infor_caiDat")
        self.btn_infor_caiDat.setMinimumSize(QSize(0, 40))

        self.horizontalLayout_4.addWidget(self.btn_infor_caiDat)


        self.verticalLayout_6.addLayout(self.horizontalLayout_4)


        self.verticalLayout_7.addWidget(self.frame_2)

        self.scroll_infor = QScrollArea(self.page_infor)
        self.scroll_infor.setObjectName(u"scroll_infor")
        self.scroll_infor.setWidgetResizable(True)
        self.scrollAreaWidgetContents_2 = QWidget()
        self.scrollAreaWidgetContents_2.setObjectName(u"scrollAreaWidgetContents_2")
        self.scrollAreaWidgetContents_2.setGeometry(QRect(0, 0, 581, 386))
        self.scroll_infor.setWidget(self.scrollAreaWidgetContents_2)

        self.verticalLayout_7.addWidget(self.scroll_infor)

        self.stackedWidget.addWidget(self.page_infor)

        self.verticalLayout_3.addWidget(self.stackedWidget)

        self.frame_footer = QFrame(self.centralwidget)
        self.frame_footer.setObjectName(u"frame_footer")
        self.frame_footer.setMaximumSize(QSize(16777215, 100))
        self.frame_footer.setFrameShape(QFrame.StyledPanel)
        self.frame_footer.setFrameShadow(QFrame.Raised)
        self.horizontalLayout = QHBoxLayout(self.frame_footer)
        self.horizontalLayout.setSpacing(3)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(-1, -1, -1, 11)
        self.btn_home = QPushButton(self.frame_footer)
        self.btn_home.setObjectName(u"btn_home")
        self.btn_home.setMinimumSize(QSize(0, 40))

        self.horizontalLayout.addWidget(self.btn_home)

        self.btn_history = QPushButton(self.frame_footer)
        self.btn_history.setObjectName(u"btn_history")
        self.btn_history.setMinimumSize(QSize(0, 40))

        self.horizontalLayout.addWidget(self.btn_history)

        self.btn_infor = QPushButton(self.frame_footer)
        self.btn_infor.setObjectName(u"btn_infor")
        self.btn_infor.setMinimumSize(QSize(0, 40))

        self.horizontalLayout.addWidget(self.btn_infor)


        self.verticalLayout_3.addWidget(self.frame_footer)

        MainWindow.setCentralWidget(self.centralwidget)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        self.stackedWidget.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"Money Hills", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"MONEY HILLS", None))
        self.btn_nap.setText(QCoreApplication.translate("MainWindow", u"+ N\u1ea1p ti\u1ec1n", None))
        self.btn_rut.setText(QCoreApplication.translate("MainWindow", u"- R\u00fat ti\u1ec1n", None))
        self.btn_QRThanhToan.setText(QCoreApplication.translate("MainWindow", u"QR Thanh to\u00e1n", None))
        self.btn_QRNhan.setText(QCoreApplication.translate("MainWindow", u"QR Nh\u1eadn ti\u1ec1n", None))
        self.label.setText("")
        self.label_soDu_title.setText(QCoreApplication.translate("MainWindow", u"S\u1ed1 d\u01b0", None))
        self.label_soDu.setText(QCoreApplication.translate("MainWindow", u"20.000.000 \u0111", None))
        self.btn_chuyenTien.setText(QCoreApplication.translate("MainWindow", u"Chuy\u1ec3n ti\u1ec1n", None))
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"L\u1ecaCH S\u1eec GIAO D\u1ecaCH", None))
        self.btn_history_all.setText(QCoreApplication.translate("MainWindow", u"T\u1ea5t c\u1ea3", None))
        self.btn_history_muaSam.setText(QCoreApplication.translate("MainWindow", u"Mua s\u1eafm", None))
        self.btn_history_chuyenTien.setText(QCoreApplication.translate("MainWindow", u"Chuy\u1ec3n ti\u1ec1n", None))
        self.btn_history_nhanTien.setText(QCoreApplication.translate("MainWindow", u"Nh\u1eadn ti\u1ec1n", None))
        self.label_infor_avt.setText("")
        self.label_infor_name.setText(QCoreApplication.translate("MainWindow", u"T\u00ean TK:", None))
        self.label_infor_stk.setText(QCoreApplication.translate("MainWindow", u"STK:", None))
        self.btn_infro_baoMat.setText(QCoreApplication.translate("MainWindow", u"B\u1ea3o m\u1eadt", None))
        self.btn_infor_nguonTien.setText(QCoreApplication.translate("MainWindow", u"Ngu\u1ed3n ti\u1ec1n", None))
        self.btn_infor_caiDat.setText(QCoreApplication.translate("MainWindow", u"C\u00e0i \u0111\u1eb7t", None))
        self.btn_home.setText(QCoreApplication.translate("MainWindow", u"Trang ch\u1ee7", None))
        self.btn_history.setText(QCoreApplication.translate("MainWindow", u"L\u1ecbch s\u1eed GD", None))
        self.btn_infor.setText(QCoreApplication.translate("MainWindow", u"T\u00f4i", None))
    # retranslateUi

