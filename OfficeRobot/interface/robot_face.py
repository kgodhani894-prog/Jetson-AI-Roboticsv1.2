# interface/robot_face.py
# Anime AI Companion v10
# Professional + friendly AI avatar
# PyQt6 only
# Jetson Orin Nano compatible


from PyQt6.QtWidgets import QWidget
from PyQt6.QtGui import (
    QPainter,
    QColor,
    QBrush,
    QPen,
    QPainterPath
)
from PyQt6.QtCore import QTimer

import math
import random
import time



class RobotFace(QWidget):

    def __init__(self, parent=None):

        super().__init__(parent)


        self.setFixedSize(
            360,
            390
        )



        # =================================================
        # Character state
        # =================================================

        self.expression = "idle"

        self.state = "idle"


        self.is_talking = False


        self.mouth_shape = "idle"



        # =================================================
        # Animation
        # =================================================

        self.t = 0


        self.bounce = 0


        self.eye_move_x = 0

        self.eye_move_y = 0



        # glow intensity

        self.glow = 0



        # smooth mouth movement

        self.current_mouth_open = 0.0

        self.target_mouth_open = 0.0



        # =================================================
        # Blink
        # =================================================

        self.blink = 0


        self.last_blink = time.time()


        self.next_blink = random.uniform(
            3,
            6
        )



        # =================================================
        # Timer
        # =================================================

        self.timer = QTimer(self)

        self.timer.timeout.connect(
            self.animate
        )

        self.timer.start(40)



    # =====================================================
    # External AI controls
    # =====================================================

    def set_expression(self, expression):

        self.expression = expression



    def set_state(self, state):

        self.state = state


        if state == "speaking":

            self.is_talking = True

            self.glow = 80


        elif state == "listening":

            self.is_talking = False

            self.glow = 120


        else:

            self.is_talking = False

            self.glow = 0



    def set_mouth_shape(self, shape):

        self.mouth_shape = shape


        self.is_talking = True



        # mouth targets

        if shape == "wide":

            self.target_mouth_open = 1.0


        elif shape == "round":

            self.target_mouth_open = .75


        elif shape == "closed":

            self.target_mouth_open = .2


        else:

            self.target_mouth_open = .4



    def stop_talking(self):

        self.is_talking = False

        self.mouth_shape = "idle"

        self.target_mouth_open = 0



    # =====================================================
    # Animation loop
    # =====================================================

    def animate(self):

        self.t += .08



        # breathing

        self.bounce = int(
            math.sin(self.t) * 3
        )



        # eye movement

        self.eye_move_x = int(
            math.sin(self.t*.7)*3
        )


        self.eye_move_y = int(
            math.sin(self.t*.5)*2
        )



        # smooth mouth

        self.current_mouth_open += (
            self.target_mouth_open -
            self.current_mouth_open
        ) * .15



        # blink

        now = time.time()


        if now - self.last_blink > self.next_blink:

            self.blink = 8

            self.last_blink = now

            self.next_blink = random.uniform(
                3,
                6
            )



        if self.blink > 0:

            self.blink -= 1



        self.update()



    # =====================================================
    # Eye renderer
    # =====================================================

    def draw_eye(
        self,
        painter,
        x,
        y,
        size,
        blinking
    ):


        x = int(x)

        y = int(y)

        size = int(size)



        painter.setPen(
            QPen(
                QColor("#111111"),
                3
            )
        )



        # -------------------------------------------------
        # Listening / focused eyes
        # -------------------------------------------------

        if self.expression == "listening":

            eye_color = QColor(
                "#161616"
            )


        else:

            eye_color = QColor(
                "#111111"
            )



        painter.setBrush(
            QBrush(
                eye_color
            )
        )



        if blinking:

            painter.drawEllipse(
                x,
                y + size//2,
                size,
                12
            )

            return



        # base eye

        painter.drawEllipse(
            x,
            y,
            size,
            int(size*1.2)
        )



        # pupil size changes

        pupil = size//2


        if self.expression == "excited":

            pupil = int(size*.62)



        painter.setBrush(
            QBrush(
                QColor("#202124")
            )
        )


        painter.drawEllipse(
            x + size//2 - pupil//2,
            y + size//2,
            pupil,
            int(size*.6)
        )



        # highlights

        painter.setBrush(
            QBrush(
                QColor("#FFFFFF")
            )
        )


        painter.drawEllipse(
            x + size//3,
            y + size//4,
            size//5,
            size//5
        )
            # =====================================================
    # AI glow effect
    # =====================================================

    def draw_glow(self, painter):

        if self.glow <= 0:

            return



        alpha = int(
            self.glow
        )


        painter.setPen(
            QPen(
                QColor(
                    120,
                    200,
                    255,
                    alpha
                ),
                0
            )
        )


        painter.setBrush(
            QBrush(
                QColor(
                    120,
                    200,
                    255,
                    alpha
                )
            )
        )


        painter.drawEllipse(
            70,
            90,
            220,
            220
        )



    # =====================================================
    # Mouth renderer
    # =====================================================

    def draw_mouth(self, painter):

        cx = 180


        # lower position

        cy = 315 + self.bounce



        # talking mouth

        if self.is_talking:


            size = int(
                25 +
                self.current_mouth_open * 45
            )



            if self.mouth_shape in [
                "wide",
                "round"
            ]:


                painter.setBrush(
                    QBrush(
                        QColor("#111111")
                    )
                )


                painter.setPen(
                    QPen(
                        QColor("#111111"),
                        2
                    )
                )


                painter.drawEllipse(
                    cx - size,
                    cy,
                    size*2,
                    size
                )



                # tongue only for open mouth

                if self.current_mouth_open > .6:


                    painter.setBrush(
                        QBrush(
                            QColor("#F28BA8")
                        )
                    )


                    painter.drawEllipse(
                        cx - size//2,
                        cy + size//2,
                        size,
                        12
                    )



                return



        # =================================================
        # Idle professional smile
        # =================================================


        painter.setPen(
            QPen(
                QColor("#111111"),
                8
            )
        )


        painter.setBrush(
            QBrush(
                QColor(
                    0,
                    0,
                    0,
                    0
                )
            )
        )


        path = QPainterPath()


        path.moveTo(
            cx - 65,
            cy
        )


        path.quadTo(
            cx,
            cy + 55,
            cx + 65,
            cy
        )


        painter.drawPath(
            path
        )



    # =====================================================
    # Final rendering
    # =====================================================

    def paintEvent(self, event):

        painter = QPainter(self)


        painter.setRenderHint(
            QPainter.RenderHint.Antialiasing
        )


        painter.fillRect(
            self.rect(),
            QColor("#F7F8FC")
        )



        # glow first

        self.draw_glow(
            painter
        )



        # happy expression

        eye_size = 125



        left_y = 105

        right_y = 105



        # thinking expression

        if self.expression == "thinking":

            left_y -= 5

            right_y += 5



        # happy eyes

        if self.expression == "happy":

            eye_size = 115



        # excited eyes

        if self.expression == "excited":

            eye_size = 130



        self.draw_eye(
            painter,
            25 + self.eye_move_x,
            left_y + self.eye_move_y + self.bounce,
            eye_size,
            self.blink > 2
        )



        self.draw_eye(
            painter,
            210 + self.eye_move_x,
            right_y + self.eye_move_y + self.bounce,
            eye_size,
            self.blink > 2
        )



        # mouth

        self.draw_mouth(
            painter
        )