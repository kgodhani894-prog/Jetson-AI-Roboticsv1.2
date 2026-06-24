from PyQt6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QTextEdit,
    QLineEdit,
    QFrame
)

from PyQt6.QtCore import Qt, QThread, pyqtSignal

import sys
import os


# FIX PATH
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
from robot_face import RobotFace
from audio.speaker import speak





# ---------------- AI THREAD ----------------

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






# ---------------- VOICE THREAD ----------------

class VoiceWorker(QThread):

    finished = pyqtSignal()

    mouth_signal = pyqtSignal(str)


    def __init__(
        self,
        text,
        start_callback,
        end_callback
    ):

        super().__init__()

        self.text = text

        self.start_callback = start_callback

        self.end_callback = end_callback




    def run(self):


        def mouth_update(shape):

            self.mouth_signal.emit(
                shape
            )



        speak(
            self.text,
            self.start_callback,
            self.end_callback,
            mouth_update
        )


        self.finished.emit()








# ---------------- MAIN UI ----------------


class HomePage(QWidget):


    def __init__(self, switch_page):

        super().__init__()


        self.switch_page = switch_page

        self.worker = None

        self.voice_worker = None



        self.setFixedSize(
            1024,
            600
        )


        self.setStyleSheet(
            "background-color:#F6F7FB;"
        )


        self.build_ui()






    def build_ui(self):


        # TITLE

        title = QLabel(
            "Office Robot Assistant",
            self
        )

        title.setGeometry(
            0,
            10,
            1024,
            40
        )

        title.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        title.setStyleSheet(
            """
            font-size:24px;
            font-weight:600;
            color:#1F2937;
            """
        )






        # ROBOT CARD


        self.robot_card = QFrame(
            self
        )

        self.robot_card.setGeometry(
            24,
            70,
            360,
            430
        )

        self.robot_card.setStyleSheet(
            """
            background:white;
            border-radius:18px;
            """
        )



        self.face = RobotFace(
            self.robot_card
        )


        self.face.move(
            0,
            20
        )








        # CHAT CARD


        self.chat_card = QFrame(
            self
        )


        self.chat_card.setGeometry(
            400,
            70,
            600,
            430
        )


        self.chat_card.setStyleSheet(
            """
            background:white;
            border-radius:18px;
            """
        )



        self.chat = QTextEdit(
            self.chat_card
        )


        self.chat.setGeometry(
            16,
            16,
            568,
            380
        )


        self.chat.setReadOnly(
            True
        )


        self.chat.setStyleSheet(
            """
            QTextEdit {
                border:none;
                background:transparent;
                font-size:14px;
                color:#111827;
            }
            """
        )


        self.chat.setText(
            "Robot: Hello! How can I help you today?"
        )








        # INPUT


        self.input = QLineEdit(
            self
        )


        self.input.setGeometry(
            400,
            520,
            470,
            50
        )


        self.input.setPlaceholderText(
            "Ask something..."
        )


        self.input.setStyleSheet(
            """
            QLineEdit {
                background:white;
                border-radius:14px;
                padding-left:12px;
                font-size:15px;
                color:#111827;
                border:1px solid #E5E7EB;
            }
            """
        )





        send = QPushButton(
            "Send",
            self
        )


        send.setGeometry(
            880,
            520,
            120,
            50
        )


        send.setStyleSheet(
            """
            background:#3B82F6;
            color:white;
            font-size:15px;
            border-radius:14px;
            """
        )


        send.clicked.connect(
            self.ask_ai
        )







        # NAVIGATION


        nav = QFrame(
            self
        )


        nav.setGeometry(
            24,
            510,
            360,
            70
        )


        nav.setStyleSheet(
            """
            background:white;
            border-radius:18px;
            """
        )



        visitor = QPushButton(
            "Visitor",
            nav
        )


        contact = QPushButton(
            "Contact",
            nav
        )


        status = QPushButton(
            "Status",
            nav
        )



        visitor.setGeometry(
            10,
            15,
            110,
            40
        )

        contact.setGeometry(
            125,
            15,
            110,
            40
        )

        status.setGeometry(
            240,
            15,
            110,
            40
        )



        for b in [
            visitor,
            contact,
            status
        ]:

            b.setStyleSheet(
                """
                background:#F3F4F6;
                border-radius:12px;
                font-size:13px;
                color:#111827;
                """
            )



        visitor.clicked.connect(
            lambda:self.switch_page("visitor")
        )

        contact.clicked.connect(
            lambda:self.switch_page("contact")
        )

        status.clicked.connect(
            lambda:self.switch_page("status")
        )









    # ---------------- AI ----------------


    def ask_ai(self):


        text = self.input.text()


        if not text.strip():

            return



        self.chat.append(
            f"\nYou: {text}"
        )


        self.input.clear()



        self.face.set_state(
            "thinking"
        )



        self.worker = AIWorker(
            text
        )


        self.worker.finished.connect(
            self.response_ready
        )


        self.worker.start()







    def response_ready(
        self,
        response
    ):


        self.chat.append(
            f"\nRobot: {response}"
        )



        self.voice_worker = VoiceWorker(
            response,
            self.start_talking,
            self.stop_talking
        )


        self.voice_worker.mouth_signal.connect(
            self.update_mouth
        )


        self.voice_worker.start()








    # ---------------- FACE CONTROL ----------------


    def start_talking(self):

        self.face.set_state(
            "idle"
        )



    def stop_talking(self):

        self.face.set_state(
            "idle"
        )


        self.face.set_mouth_shape(
            "smile"
        )



    def update_mouth(
        self,
        shape
    ):

        self.face.set_mouth_shape(
            shape
        )