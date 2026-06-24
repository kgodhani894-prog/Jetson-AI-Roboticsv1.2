from PyQt6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout
)

from PyQt6.QtCore import Qt



class StatusPage(QWidget):

    def __init__(self, switch_page):

        super().__init__()

        self.switch_page = switch_page

        self.build()



    def build(self):


        title = QLabel(
            "ROBOT STATUS"
        )

        title.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        title.setStyleSheet(
            """
            font-size:40px;
            font-weight:bold;
            color:#2563EB;
            """
        )



        systems = QLabel(
            """
            AI Assistant: Online

            Camera: Connected

            Microphone: Connected

            Motors: Ready

            Navigation: Ready

            Battery: --
            """
        )

        systems.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        systems.setStyleSheet(
            """
            font-size:26px;
            """
        )



        back_button = QPushButton(
            "Back"
        )


        back_button.clicked.connect(
            lambda:
            self.switch_page("home")
        )



        layout = QVBoxLayout()


        layout.addWidget(
            title
        )


        layout.addWidget(
            systems
        )


        layout.addWidget(
            back_button
        )


        self.setLayout(
            layout
        )