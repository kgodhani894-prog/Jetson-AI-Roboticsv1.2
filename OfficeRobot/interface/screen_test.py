import sys

# Disable Qt scaling issues
import os

os.environ["QT_AUTO_SCREEN_SCALE_FACTOR"] = "0"
os.environ["QT_ENABLE_HIGHDPI_SCALING"] = "0"


from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QPushButton
)

from PyQt6.QtCore import Qt



class TestScreen(QWidget):


    def __init__(self):

        super().__init__()


        self.setFixedSize(
            1024,
            600
        )


        self.setStyleSheet(
            """
            background-color: white;
            """
        )


        title = QLabel(
            self
        )

        title.setText(
            "OFFICE ROBOT TEST"
        )


        title.setGeometry(
            300,
            50,
            500,
            60
        )


        title.setStyleSheet(
            """
            color: black;
            background-color: yellow;
            font-size:32px;
            font-weight:bold;
            """
        )



        text = QLabel(
            self
        )

        text.setText(
            "DISPLAY RENDER TEST"
        )


        text.setGeometry(
            300,
            200,
            500,
            60
        )


        text.setStyleSheet(
            """
            color:red;
            background-color:white;
            font-size:28px;
            """
        )



        button = QPushButton(
            self
        )


        button.setText(
            "PRESS ME"
        )


        button.setGeometry(
            350,
            350,
            300,
            80
        )


        button.setStyleSheet(
            """
            color:white;
            background-color:blue;
            font-size:24px;
            """
        )





app = QApplication(
    sys.argv
)


window = TestScreen()


window.show()


sys.exit(
    app.exec()
)