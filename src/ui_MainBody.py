# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'new_MainBody.ui'
##
## Created by: Qt User Interface Compiler version 6.11.1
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
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QLabel, QPushButton,
    QScrollArea, QSizePolicy, QVBoxLayout, QWidget)

from Custom_Widgets.QCustomComponent import QCustomComponent
from Custom_Widgets.QCustomHorizontalSeparator import QCustomHorizontalSeparator
from Custom_Widgets.QCustomProgressBars import QCustomRoundProgressBar
class Ui_CustomComponent(object):
    def setupUi(self, CustomComponent):
        if not CustomComponent.objectName():
            CustomComponent.setObjectName(u"CustomComponent")
        CustomComponent.resize(988, 625)
        self.verticalLayout = QVBoxLayout(CustomComponent)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.widget = QWidget(CustomComponent)
        self.widget.setObjectName(u"widget")
        self.verticalLayout_2 = QVBoxLayout(self.widget)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.label = QLabel(self.widget)
        self.label.setObjectName(u"label")
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_2.addWidget(self.label)

        self.widget_5 = QWidget(self.widget)
        self.widget_5.setObjectName(u"widget_5")
        self.horizontalLayout_2 = QHBoxLayout(self.widget_5)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.pushButton = QPushButton(self.widget_5)
        self.pushButton.setObjectName(u"pushButton")
        icon = QIcon()
        icon.addFile(u":/material_design/icons/material_design/electric_bolt.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton.setIcon(icon)

        self.horizontalLayout_2.addWidget(self.pushButton)

        self.pushButton_2 = QPushButton(self.widget_5)
        self.pushButton_2.setObjectName(u"pushButton_2")
        icon1 = QIcon()
        icon1.addFile(u":/material_design/icons/material_design/water.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton_2.setIcon(icon1)

        self.horizontalLayout_2.addWidget(self.pushButton_2)

        self.pushButton_3 = QPushButton(self.widget_5)
        self.pushButton_3.setObjectName(u"pushButton_3")
        icon2 = QIcon()
        icon2.addFile(u":/material_design/icons/material_design/phone.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton_3.setIcon(icon2)

        self.horizontalLayout_2.addWidget(self.pushButton_3)

        self.pushButton_4 = QPushButton(self.widget_5)
        self.pushButton_4.setObjectName(u"pushButton_4")
        icon3 = QIcon()
        icon3.addFile(u":/font_awesome_solid/icons/font_awesome/solid/money-bill-1-wave.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton_4.setIcon(icon3)

        self.horizontalLayout_2.addWidget(self.pushButton_4)


        self.verticalLayout_2.addWidget(self.widget_5)

        self.customHorizontalSeparator = QCustomHorizontalSeparator(self.widget)
        self.customHorizontalSeparator.setObjectName(u"customHorizontalSeparator")

        self.verticalLayout_2.addWidget(self.customHorizontalSeparator)


        self.verticalLayout.addWidget(self.widget)

        self.widget_2 = QWidget(CustomComponent)
        self.widget_2.setObjectName(u"widget_2")
        self.verticalLayout_3 = QVBoxLayout(self.widget_2)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.label_2 = QLabel(self.widget_2)
        self.label_2.setObjectName(u"label_2")

        self.verticalLayout_3.addWidget(self.label_2)

        self.scrollArea = QScrollArea(self.widget_2)
        self.scrollArea.setObjectName(u"scrollArea")
        self.scrollArea.setWidgetResizable(True)
        self.scrollAreaWidgetContents = QWidget()
        self.scrollAreaWidgetContents.setObjectName(u"scrollAreaWidgetContents")
        self.scrollAreaWidgetContents.setGeometry(QRect(0, 0, 950, 422))
        self.customRoundProgressBar = QCustomRoundProgressBar(self.scrollAreaWidgetContents)
        self.customRoundProgressBar.setObjectName(u"customRoundProgressBar")
        self.customRoundProgressBar.setGeometry(QRect(80, 60, 160, 160))
        self.customRoundProgressBar_2 = QCustomRoundProgressBar(self.scrollAreaWidgetContents)
        self.customRoundProgressBar_2.setObjectName(u"customRoundProgressBar_2")
        self.customRoundProgressBar_2.setGeometry(QRect(340, 70, 160, 160))
        self.customRoundProgressBar_3 = QCustomRoundProgressBar(self.scrollAreaWidgetContents)
        self.customRoundProgressBar_3.setObjectName(u"customRoundProgressBar_3")
        self.customRoundProgressBar_3.setGeometry(QRect(610, 70, 160, 160))
        self.label_3 = QLabel(self.scrollAreaWidgetContents)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setGeometry(QRect(140, 260, 49, 16))
        self.label_4 = QLabel(self.scrollAreaWidgetContents)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setGeometry(QRect(400, 260, 49, 16))
        self.label_5 = QLabel(self.scrollAreaWidgetContents)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setGeometry(QRect(660, 260, 49, 16))
        self.scrollArea.setWidget(self.scrollAreaWidgetContents)

        self.verticalLayout_3.addWidget(self.scrollArea)


        self.verticalLayout.addWidget(self.widget_2)

        self.widget_3 = QWidget(CustomComponent)
        self.widget_3.setObjectName(u"widget_3")
        self.widget_3.setEnabled(True)

        self.verticalLayout.addWidget(self.widget_3)

        self.widget_4 = QWidget(CustomComponent)
        self.widget_4.setObjectName(u"widget_4")

        self.verticalLayout.addWidget(self.widget_4)


        self.retranslateUi(CustomComponent)

        QMetaObject.connectSlotsByName(CustomComponent)
    # setupUi

    def retranslateUi(self, CustomComponent):
        CustomComponent.setWindowTitle(QCoreApplication.translate("CustomComponent", u"CustomComponent", None))
        self.label.setText(QCoreApplication.translate("CustomComponent", u"UMS DASHBOARD", None))
        self.pushButton.setText(QCoreApplication.translate("CustomComponent", u"Electricity", None))
        self.pushButton_2.setText(QCoreApplication.translate("CustomComponent", u"Water", None))
        self.pushButton_3.setText(QCoreApplication.translate("CustomComponent", u"Airtime", None))
        self.pushButton_4.setText(QCoreApplication.translate("CustomComponent", u"Dept. Allowance", None))
        self.label_2.setText(QCoreApplication.translate("CustomComponent", u"Sample Graphs", None))
        self.label_3.setText(QCoreApplication.translate("CustomComponent", u"TextLabel", None))
        self.label_4.setText(QCoreApplication.translate("CustomComponent", u"TextLabel", None))
        self.label_5.setText(QCoreApplication.translate("CustomComponent", u"TextLabel", None))
    # retranslateUi

