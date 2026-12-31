import sys
from CanvasDessin import CanvasDessin
from PyQt5.QtWidgets import QApplication, QMainWindow

class Dessin(QMainWindow) :

    def __init__():
        super.__init__()
        self.canvas = CanvasDessin()
        self.setCentralWidget(self.canvas)



def main(args) :
    app = QApplication(args)
    win = Dessin()
    win.show()
    sys.exit(app.exec_())






if __name__ ="__main__" :
    main(sys.argv)
