from PyQt6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QLineEdit
)

from PyQt6.QtCore import Qt



class VisitorPage(QWidget):

    def __init__(self, switch_page):

        super().__init__()

        self.switch_page = switch_page

        self.build()



    def build(self):


        title = QLabel(
            "VISITOR CHECK-IN"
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



        greeting = QLabel(
            "Welcome! Please enter your information."
        )

        greeting.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        greeting.setStyleSheet(
            """
            font-size:24px;
            """
        )



        name_input = QLineEdit()

        name_input.setPlaceholderText(
            "Your name"
        )



        company_input = QLineEdit()

        company_input.setPlaceholderText(
            "Company or organization"
        )



        host_input = QLineEdit()

        host_input.setPlaceholderText(
            "Who are you visiting?"
        )



        check_in_button = QPushButton(
            "Check In"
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
            greeting
        )


        layout.addWidget(
            name_input
        )


        layout.addWidget(
            company_input
        )


        layout.addWidget(
            host_input
        )


        layout.addWidget(
            check_in_button
        )


        layout.addWidget(
            back_button
        )


        self.setLayout(
            layout
        )