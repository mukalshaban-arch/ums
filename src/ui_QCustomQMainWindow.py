# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'new_QCustomQMainWindow.ui'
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
    QSizePolicy, QVBoxLayout, QWidget)

from Custom_Widgets.QCustomComponentContainer import QCustomComponentContainer
from Custom_Widgets.QCustomHorizontalSeparator import QCustomHorizontalSeparator
from Custom_Widgets.QCustomQMainWindow import QCustomQMainWindow
class Ui_CustomMainWindow(object):
    def setupUi(self, CustomMainWindow):
        if not CustomMainWindow.objectName():
            CustomMainWindow.setObjectName(u"CustomMainWindow")
        CustomMainWindow.resize(638, 436)
        self.centralwidget = QWidget(CustomMainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.horizontalLayout = QHBoxLayout(self.centralwidget)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.widget = QWidget(self.centralwidget)
        self.widget.setObjectName(u"widget")

        self.horizontalLayout.addWidget(self.widget)

        self.widget_2 = QWidget(self.centralwidget)
        self.widget_2.setObjectName(u"widget_2")
        self.verticalLayout = QVBoxLayout(self.widget_2)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.headerComponentContainer = QCustomComponentContainer(self.widget_2)
        self.headerComponentContainer.setObjectName(u"headerComponentContainer")
        self.headerComponentContainer.setProperty(u"previewComponent", True)

        self.verticalLayout.addWidget(self.headerComponentContainer, 0, Qt.AlignmentFlag.AlignTop)

        self.customHorizontalSeparator = QCustomHorizontalSeparator(self.widget_2)
        self.customHorizontalSeparator.setObjectName(u"customHorizontalSeparator")

        self.verticalLayout.addWidget(self.customHorizontalSeparator)

        self.mainBodyComponentContainer = QCustomComponentContainer(self.widget_2)
        self.mainBodyComponentContainer.setObjectName(u"mainBodyComponentContainer")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.mainBodyComponentContainer.sizePolicy().hasHeightForWidth())
        self.mainBodyComponentContainer.setSizePolicy(sizePolicy)
        self.mainBodyComponentContainer.setProperty(u"previewComponent", True)

        self.verticalLayout.addWidget(self.mainBodyComponentContainer)

        self.customHorizontalSeparator_2 = QCustomHorizontalSeparator(self.widget_2)
        self.customHorizontalSeparator_2.setObjectName(u"customHorizontalSeparator_2")

        self.verticalLayout.addWidget(self.customHorizontalSeparator_2)

        self.footerComponentContainer = QCustomComponentContainer(self.widget_2)
        self.footerComponentContainer.setObjectName(u"footerComponentContainer")
        self.footerComponentContainer.setProperty(u"previewComponent", True)

        self.verticalLayout.addWidget(self.footerComponentContainer, 0, Qt.AlignmentFlag.AlignBottom)


        self.horizontalLayout.addWidget(self.widget_2)

        self.widget_3 = QWidget(self.centralwidget)
        self.widget_3.setObjectName(u"widget_3")

        self.horizontalLayout.addWidget(self.widget_3)

        CustomMainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(CustomMainWindow)

        QMetaObject.connectSlotsByName(CustomMainWindow)
    # setupUi

    def retranslateUi(self, CustomMainWindow):
        CustomMainWindow.setWindowTitle(QCoreApplication.translate("CustomMainWindow", u"Custom MainWindow", None))
        self.headerComponentContainer.setProperty(u"filePath", QCoreApplication.translate("CustomMainWindow", u"src\\ui_Header.py", None))
        self.mainBodyComponentContainer.setProperty(u"filePath", QCoreApplication.translate("CustomMainWindow", u"src\\ui_MainBody.py", None))
        self.footerComponentContainer.setProperty(u"filePath", QCoreApplication.translate("CustomMainWindow", u"src\\ui_Footer.py", None))
    # retranslateUi

