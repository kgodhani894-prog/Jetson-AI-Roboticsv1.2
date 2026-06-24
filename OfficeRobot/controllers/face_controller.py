# controllers/face_controller.py
#
# Bridge between:
# AI system
# Voice system
# Robot face animation
#
# Jetson Orin Nano compatible


class FaceController:


    def __init__(self, face):

        self.face = face



    # -------------------------
    # Listening
    # -------------------------

    def start_listening(self):

        if self.face:

            self.face.set_state(
                "listening"
            )



    # -------------------------
    # Thinking
    # -------------------------

    def start_thinking(self):

        if self.face:

            self.face.set_expression(
                "thinking"
            )



    # -------------------------
    # Speaking
    # -------------------------

    def start_speaking(self):

        if self.face:

            self.face.set_state(
                "speaking"
            )



    # -------------------------
    # Mouth movement
    # -------------------------

    def mouth(self, shape):

        if self.face:

            self.face.set_mouth_shape(
                shape
            )



    # -------------------------
    # Expressions
    # -------------------------

    def happy(self):

        if self.face:

            self.face.set_expression(
                "happy"
            )



    def excited(self):

        if self.face:

            self.face.set_expression(
                "excited"
            )



    def idle(self):

        if self.face:

            self.face.stop_talking()

            self.face.set_expression(
                "idle"
            )



    # -------------------------
    # Emergency reset
    # -------------------------

    def reset(self):

        if self.face:

            self.face.stop_talking()

            self.face.set_expression(
                "idle"
            )