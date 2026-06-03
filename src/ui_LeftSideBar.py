# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'new_LeftSideBar.ui'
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
from Custom_Widgets.QCustomSidebar import QCustomSidebar
from Custom_Widgets.QCustomSidebarButton import QCustomSidebarButton
class Ui_CustomComponent(object):
    def setupUi(self, CustomComponent):
        if not CustomComponent.objectName():
            CustomComponent.setObjectName(u"CustomComponent")
        CustomComponent.resize(400, 556)
        self.verticalLayout = QVBoxLayout(CustomComponent)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.leftSidebar = QCustomSidebar(CustomComponent)
        self.leftSidebar.setObjectName(u"leftSidebar")
        self.leftSidebar.setEnabled(True)
        self.verticalLayout_2 = QVBoxLayout(self.leftSidebar)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.widget = QWidget(self.leftSidebar)
        self.widget.setObjectName(u"widget")
        self.horizontalLayout = QHBoxLayout(self.widget)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.customSidebarButton = QCustomSidebarButton(self.widget)
        self.customSidebarButton.setObjectName(u"customSidebarButton")

        self.horizontalLayout.addWidget(self.customSidebarButton)


        self.verticalLayout_2.addWidget(self.widget)

        self.scrollArea = QScrollArea(self.leftSidebar)
        self.scrollArea.setObjectName(u"scrollArea")
        self.scrollArea.setWidgetResizable(True)
        self.scrollAreaWidgetContents = QWidget()
        self.scrollAreaWidgetContents.setObjectName(u"scrollAreaWidgetContents")
        self.scrollAreaWidgetContents.setGeometry(QRect(0, 0, 205, 488))
        self.verticalLayout_3 = QVBoxLayout(self.scrollAreaWidgetContents)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.widget_2 = QWidget(self.scrollAreaWidgetContents)
        self.widget_2.setObjectName(u"widget_2")
        self.verticalLayout_4 = QVBoxLayout(self.widget_2)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.customSidebarButton_2 = QCustomSidebarButton(self.widget_2)
        self.customSidebarButton_2.setObjectName(u"customSidebarButton_2")

        self.verticalLayout_4.addWidget(self.customSidebarButton_2)

        self.customSidebarButton_3 = QCustomSidebarButton(self.widget_2)
        self.customSidebarButton_3.setObjectName(u"customSidebarButton_3")

        self.verticalLayout_4.addWidget(self.customSidebarButton_3)

        self.customSidebarButton_4 = QCustomSidebarButton(self.widget_2)
        self.customSidebarButton_4.setObjectName(u"customSidebarButton_4")

        self.verticalLayout_4.addWidget(self.customSidebarButton_4)

        self.customSidebarButton_5 = QCustomSidebarButton(self.widget_2)
        self.customSidebarButton_5.setObjectName(u"customSidebarButton_5")

        self.verticalLayout_4.addWidget(self.customSidebarButton_5)


        self.verticalLayout_3.addWidget(self.widget_2)

        self.widget_3 = QWidget(self.scrollAreaWidgetContents)
        self.widget_3.setObjectName(u"widget_3")
        self.verticalLayout_5 = QVBoxLayout(self.widget_3)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.customSidebarButton_6 = QCustomSidebarButton(self.widget_3)
        self.customSidebarButton_6.setObjectName(u"customSidebarButton_6")

        self.verticalLayout_5.addWidget(self.customSidebarButton_6)

        self.customSidebarButton_7 = QCustomSidebarButton(self.widget_3)
        self.customSidebarButton_7.setObjectName(u"customSidebarButton_7")

        self.verticalLayout_5.addWidget(self.customSidebarButton_7)


        self.verticalLayout_3.addWidget(self.widget_3)

        self.scrollArea.setWidget(self.scrollAreaWidgetContents)

        self.verticalLayout_2.addWidget(self.scrollArea)


        self.verticalLayout.addWidget(self.leftSidebar)


        self.retranslateUi(CustomComponent)

        QMetaObject.connectSlotsByName(CustomComponent)
    # setupUi

    def retranslateUi(self, CustomComponent):
        CustomComponent.setWindowTitle(QCoreApplication.translate("CustomComponent", u"CustomComponent", None))
        self.leftSidebar.setProperty(u"defaultWidth", QCoreApplication.translate("CustomComponent", u"225", None))
        self.leftSidebar.setProperty(u"expandedWidth", QCoreApplication.translate("CustomComponent", u"225", None))
        self.customSidebarButton.setText(QCoreApplication.translate("CustomComponent", u"Menu", None))
        self.customSidebarButton_2.setProperty(u"labelText", QCoreApplication.translate("CustomComponent", u"Home", None))
        self.customSidebarButton_3.setProperty(u"labelText", QCoreApplication.translate("CustomComponent", u"Messages", None))
        self.customSidebarButton_4.setProperty(u"labelText", QCoreApplication.translate("CustomComponent", u"Integration", None))
        self.customSidebarButton_5.setProperty(u"labelText", QCoreApplication.translate("CustomComponent", u"Reports", None))
        self.customSidebarButton_6.setProperty(u"labelText", QCoreApplication.translate("CustomComponent", u"Contact IT", None))
        self.customSidebarButton_7.setProperty(u"labelText", QCoreApplication.translate("CustomComponent", u"Explore", None))
    # retranslateUi

