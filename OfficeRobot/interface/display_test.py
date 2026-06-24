import os

# Fix Qt rendering on Waveshare display
os.environ["QT_AUTO_SCREEN_SCALE_FACTOR"] = "0"
os.environ["QT_ENABLE_HIGHDPI_SCALING"] = "0"


import sys


from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QPushButton,
    QLineEdit
)

from PyQt6.QtCore import Qt





class DisplayTest(QWidget):


    def __init__(self):

        super().__init__()


        self.setWindowTitle(
            "Display Test"
        )


        self.setFixedSize(
            1024,
            600
        )


        self.setStyleSheet(
            """
            background-color:white;
            """
        )



        # Top-left marker

        top_left = QLabel(
            "TOP LEFT",
            self
        )

        top_left.setGeometry(
            20,
            20,
            200,
            40
        )


        top_left.setStyleSheet(
            """
            color:black;
            font-size:18px;
            """
        )



        # Bottom-right marker

        bottom_right = QLabel(
            "BOTTOM RIGHT",
            self
        )


        bottom_right.setGeometry(
            820,
            540,
            200,
            40
        )


        bottom_right.setStyleSheet(
            """
            color:black;
            font-size:18px;
            """
        )



        # Title

        title = QLabel(
            "1024 x 600 DISPLAY TEST",
            self
        )


        title.setGeometry(
            200,
            70,
            624,
            60
        )


        title.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )


        title.setStyleSheet(
            """
            color:black;
            font-size:28px;
            font-weight:bold;
            """
        )



        # Text tests

        small = QLabel(
            "Small Text - 18px",
            self
        )


        small.setGeometry(
            100,
            170,
            300,
            50
        )


        small.setStyleSheet(
            """
            color:black;
            font-size:18px;
            """
        )



        medium = QLabel(
            "Medium Text - 24px",
            self
        )


        medium.setGeometry(
            100,
            240,
            400,
            60
        )


        medium.setStyleSheet(
            """
            color:black;
            font-size:24px;
            """
        )



        large = QLabel(
            "Large Text - 32px",
            self
        )


        large.setGeometry(
            100,
            320,
            450,
            70
        )


        large.setStyleSheet(
            """
            color:black;
            font-size:32px;
            """
        )



        # Button test

        button = QPushButton(
            "TOUCH TEST",
            self
        )


        button.setGeometry(
            600,
            200,
            300,
            80
        )


        button.setStyleSheet(
            """
            background-color:#2563EB;
            color:white;
            font-size:24px;
            border-radius:15px;
            """
        )



        # Input test

        input_box = QLineEdit(
            self
        )


        input_box.setGeometry(
            600,
            330,
            300,
            60
        )


        input_box.setPlaceholderText(
            "Input test"
        )


        input_box.setStyleSheet(
            """
            color:black;
            background:white;
            font-size:20px;
            border:2px solid black;
            """
        )





app = QApplication(
    sys.argv
)


window = DisplayTest()


# Force fullscreen kiosk mode

window.showFullScreen()


sys.exit(
    app.exec()
)