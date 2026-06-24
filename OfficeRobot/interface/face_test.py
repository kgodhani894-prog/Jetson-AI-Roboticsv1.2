import sys

from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout

from robot_face import RobotFace



app = QApplication(sys.argv)


window = QWidget()

layout = QVBoxLayout()


face = RobotFace()


layout.addWidget(
    face
)


window.setLayout(
    layout
)


window.resize(
    400,
    400
)


window.show()


sys.exit(
    app.exec()
)