import os
import sys


# ALWAYS allow imports from project root

sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)
import os

# CRITICAL: fix Qt scaling on Waveshare screens
os.environ["QT_AUTO_SCREEN_SCALE_FACTOR"] = "0"
os.environ["QT_ENABLE_HIGHDPI_SCALING"] = "0"


import sys

from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QStackedWidget,
    QVBoxLayout
)

from PyQt6.QtCore import Qt

from pages.home import HomePage
from pages.visitor import VisitorPage
from pages.contact import ContactPage
from pages.status import StatusPage




class OfficeRobotUI(QWidget):


    def __init__(self):

        super().__init__()


        self.setWindowTitle(
            "Office Robot"
        )


        # FORCE kiosk mode base size (Waveshare)

        self.setFixedSize(
            1024,
            600
        )


        # IMPORTANT: prevent dragging/moving behavior

        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint
        )


        self.build_ui()



    def build_ui(self):


        self.stack = QStackedWidget()


        self.pages = {}


        self.pages["home"] = HomePage(
            self.change_page
        )


        self.pages["visitor"] = VisitorPage(
            self.change_page
        )


        self.pages["contact"] = ContactPage(
            self.change_page
        )


        self.pages["status"] = StatusPage(
            self.change_page
        )



        for page in self.pages.values():

            self.stack.addWidget(
                page
            )



        layout = QVBoxLayout()

        layout.setContentsMargins(
            0,
            0,
            0,
            0
        )

        layout.setSpacing(
            0
        )


        layout.addWidget(
            self.stack
        )


        self.setLayout(
            layout
        )



        # start screen

        self.change_page(
            "home"
        )



    def change_page(self, name):

        if name in self.pages:

            self.stack.setCurrentWidget(
                self.pages[name]
            )





app = QApplication(
    sys.argv
)


window = OfficeRobotUI()

# CRITICAL: fullscreen kiosk mode
window.showFullScreen()

sys.exit(
    app.exec()
)