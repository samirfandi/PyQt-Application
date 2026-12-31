
from PyQt5.QtWidgets import QWidget


class CanvasDessin(QWidget) :

    def __init__(self):
        super().__init__()
        self.setMinimumSize(400, 300)