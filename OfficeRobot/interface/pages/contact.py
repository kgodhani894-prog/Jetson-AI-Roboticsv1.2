from PyQt6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QLineEdit,
    QListWidget
)

from PyQt6.QtCore import Qt



class ContactPage(QWidget):

    def __init__(self, switch_page):

        super().__init__()

        self.switch_page = switch_page

        self.build()



    def build(self):


        title = QLabel(
            "CONTACT EMPLOYEE"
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



        description = QLabel(
            "Find an employee or notify someone."
        )

        description.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        description.setStyleSheet(
            """
            font-size:24px;
            """
        )



        search = QLineEdit()

        search.setPlaceholderText(
            "Search employee name..."
        )



        employees = QListWidget()

        employees.addItems(
            [
                "John Smith - Engineering",
                "Sarah Johnson - Human Resources",
                "Michael Lee - Management",
                "Emily Davis - Accounting"
            ]
        )



        contact_button = QPushButton(
            "Notify Employee"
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
            description
        )


        layout.addWidget(
            search
        )


        layout.addWidget(
            employees
        )


        layout.addWidget(
            contact_button
        )


        layout.addWidget(
            back_button
        )


        self.setLayout(
            layout
        )