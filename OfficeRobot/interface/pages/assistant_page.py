from PyQt6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QTextEdit,
    QLineEdit
)

from PyQt6.QtCore import (
    Qt,
    QThread,
    pyqtSignal
)

import sys
import os


sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.dirname(
                os.path.abspath(__file__)
            )
        )
    )
)


from ai.office_assistant import ask_office_ai





class AIWorker(QThread):

    finished = pyqtSignal(str)



    def __init__(self, message):

        super().__init__()

        self.message = message



    def run(self):

        response = ask_office_ai(
            self.message
        )

        self.finished.emit(
            response
        )







class AssistantPage(QWidget):


    def __init__(
        self,
        switch_page,
        face=None
    ):

        super().__init__()


        self.switch_page = switch_page

        self.face = face

        self.worker = None


        self.build()



    def build(self):


        title = QLabel(
            "AI ASSISTANT"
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



        self.message_area = QTextEdit()


        self.message_area.setReadOnly(
            True
        )


        self.message_area.setText(
            "Hello! How can I help you today?"
        )



        self.input_box = QLineEdit()


        self.input_box.setPlaceholderText(
            "Ask me something..."
        )



        send_button = QPushButton(
            "Send"
        )


        send_button.clicked.connect(
            self.send_message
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
            self.message_area
        )


        layout.addWidget(
            self.input_box
        )


        layout.addWidget(
            send_button
        )


        layout.addWidget(
            back_button
        )


        self.setLayout(
            layout
        )




    def send_message(self):


        message = self.input_box.text()


        if message == "":

            return



        self.message_area.append(
            "\nYou:\n" + message
        )


        self.input_box.clear()



        # Face changes to thinking

        if self.face:

            self.face.set_state(
                "thinking"
            )



        self.message_area.append(
            "\nThinking..."
        )



        self.worker = AIWorker(
            message
        )


        self.worker.finished.connect(
            self.display_response
        )


        self.worker.start()





    def display_response(
        self,
        response
    ):


        self.message_area.append(
            "\nRobot:\n" + response
        )


        # Face changes to speaking

        if self.face:

            self.face.set_state(
                "speaking"
            )