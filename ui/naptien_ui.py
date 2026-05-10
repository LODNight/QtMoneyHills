# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'naptien.ui'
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
    QLineEdit, QMainWindow, QPushButton, QScrollArea,
    QSizePolicy, QSpacerItem, QStatusBar, QVBoxLayout,
    QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(566, 674)
        MainWindow.setStyleSheet(u"QMainWindow, QWidget{\n"
" 	background-color: rgb(37, 37, 37);\n"
"	color: white\n"
"}\n"
"\n"
"QFrame {	\n"
"	background-color: rgb(47, 47, 47);\n"
"	border-radius: 7px\n"
"}\n"
"\n"
"QPushButton{\n"
"	background-color: rgb(47, 47, 47);\n"
"	border-radius: 10px\n"
"}\n"
"QPushButton:hover{\n"
"	background-color: rgb(97, 97, 97);\n"
"}\n"
"\n"
"QPushButton:pressed{\n"
"	background-color: rgb(129, 129, 129);\n"
"}\n"
"#line_napTien{\n"
"	background-color: rgb(54, 54, 54);\n"
"	border: 0px solid;\n"
"	border-radius: 7px\n"
"}\n"
"\n"
"#label_8, #label_2{\n"
"	background-color: rgb(37, 37, 37);\n"
"}\n"
"\n"
"\n"
"#btn_back{\n"
"	border-radius: 3px\n"
"}")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout_3 = QVBoxLayout(self.centralwidget)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.btn_back = QPushButton(self.centralwidget)
        self.btn_back.setObjectName(u"btn_back")
        self.btn_back.setMinimumSize(QSize(90, 40))

        self.horizontalLayout_4.addWidget(self.btn_back)

        self.label_2 = QLabel(self.centralwidget)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setMaximumSize(QSize(16777215, 70))
        font = QFont()
        font.setPointSize(12)
        font.setBold(True)
        font.setItalic(False)
        self.label_2.setFont(font)
        self.label_2.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_4.addWidget(self.label_2)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_4.addItem(self.horizontalSpacer_2)


        self.verticalLayout_3.addLayout(self.horizontalLayout_4)

        self.frame = QFrame(self.centralwidget)
        self.frame.setObjectName(u"frame")
        self.frame.setFrameShape(QFrame.StyledPanel)
        self.frame.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_3 = QHBoxLayout(self.frame)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.frame_2 = QFrame(self.frame)
        self.frame_2.setObjectName(u"frame_2")
        self.frame_2.setFrameShape(QFrame.StyledPanel)
        self.frame_2.setFrameShadow(QFrame.Raised)
        self.horizontalLayout = QHBoxLayout(self.frame_2)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.label_4 = QLabel(self.frame_2)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setMaximumSize(QSize(50, 50))
        self.label_4.setPixmap(QPixmap(u"../images/money.png"))
        self.label_4.setScaledContents(True)

        self.horizontalLayout.addWidget(self.label_4)

        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(15, -1, -1, -1)
        self.label = QLabel(self.frame_2)
        self.label.setObjectName(u"label")
        font1 = QFont()
        font1.setPointSize(8)
        font1.setBold(False)
        self.label.setFont(font1)

        self.verticalLayout.addWidget(self.label)

        self.label_money = QLabel(self.frame_2)
        self.label_money.setObjectName(u"label_money")
        font2 = QFont()
        font2.setPointSize(10)
        font2.setItalic(False)
        self.label_money.setFont(font2)

        self.verticalLayout.addWidget(self.label_money)


        self.horizontalLayout.addLayout(self.verticalLayout)


        self.horizontalLayout_3.addWidget(self.frame_2)

        self.frame_3 = QFrame(self.frame)
        self.frame_3.setObjectName(u"frame_3")
        self.frame_3.setFrameShape(QFrame.StyledPanel)
        self.frame_3.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_2 = QHBoxLayout(self.frame_3)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")

        self.horizontalLayout_3.addWidget(self.frame_3)


        self.verticalLayout_3.addWidget(self.frame)

        self.label_8 = QLabel(self.centralwidget)
        self.label_8.setObjectName(u"label_8")

        self.verticalLayout_3.addWidget(self.label_8)

        self.line_napTien = QLineEdit(self.centralwidget)
        self.line_napTien.setObjectName(u"line_napTien")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.line_napTien.sizePolicy().hasHeightForWidth())
        self.line_napTien.setSizePolicy(sizePolicy)
        self.line_napTien.setMinimumSize(QSize(0, 50))
        self.line_napTien.setSizeIncrement(QSize(0, 0))
        self.line_napTien.setBaseSize(QSize(0, 0))
        font3 = QFont()
        font3.setPointSize(15)
        self.line_napTien.setFont(font3)
        self.line_napTien.setFrame(True)
        self.line_napTien.setCursorPosition(0)

        self.verticalLayout_3.addWidget(self.line_napTien)

        self.scrollArea_2 = QScrollArea(self.centralwidget)
        self.scrollArea_2.setObjectName(u"scrollArea_2")
        self.scrollArea_2.setWidgetResizable(True)
        self.scrollAreaWidgetContents_2 = QWidget()
        self.scrollAreaWidgetContents_2.setObjectName(u"scrollAreaWidgetContents_2")
        self.scrollAreaWidgetContents_2.setGeometry(QRect(0, 0, 544, 157))
        self.scrollArea_2.setWidget(self.scrollAreaWidgetContents_2)

        self.verticalLayout_3.addWidget(self.scrollArea_2)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_3.addItem(self.verticalSpacer)

        self.btn_save = QPushButton(self.centralwidget)
        self.btn_save.setObjectName(u"btn_save")
        self.btn_save.setMinimumSize(QSize(0, 70))
        font4 = QFont()
        font4.setPointSize(15)
        font4.setBold(True)
        self.btn_save.setFont(font4)

        self.verticalLayout_3.addWidget(self.btn_save)

        MainWindow.setCentralWidget(self.centralwidget)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.btn_back.setText(QCoreApplication.translate("MainWindow", u"<  Back", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"N\u1ea1p ti\u1ec1n", None))
        self.label_4.setText("")
        self.label.setText(QCoreApplication.translate("MainWindow", u"S\u1ed1 d\u01b0", None))
        self.label_money.setText(QCoreApplication.translate("MainWindow", u"24.000 \u0111", None))
        self.label_8.setText(QCoreApplication.translate("MainWindow", u"S\u1ed1 ti\u1ec1n c\u1ea7n n\u1ea1p:", None))
        self.line_napTien.setPlaceholderText(QCoreApplication.translate("MainWindow", u"0.000", None))
        self.btn_save.setText(QCoreApplication.translate("MainWindow", u"N\u1ea0P TI\u1ec0N", None))
    # retranslateUi

