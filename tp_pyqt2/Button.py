import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QWidget
from PyQt5.QtCore import QRect
from PyQt5.QtGui import QColor

class canvasButton(QWidget) :

    ## variable de classe : couleur par défaut, partagée par tous les boutons
    defaultCol = QColor(200, 200, 200)   # gris clair

    def __init__(self) :
        super().__init__()
        ## variable d'instance : bounding box de CE bouton (dimensions arbitraires)
        self.bbox = QRect(100, 100, 500, 4440) # x=10, y=10, largeur=100, hauteur=50
            
    def mouseMoveEvent(self, event) :
        print("mouseMoveEvent : Mouse movement, position =", event.pos())
        super().mouseMoveEvent(event)
    
    def mousePressEvent(self, event) :
        print("mousePressEvent : Pressed position =", event.pos())
        super().mousePressEvent(event)
    
    def mouseReleaseEvent(self, event) :
        print("mouseReleaseEvent : Released position =", event.pos())
        super().mouseReleaseEvent(event)

def main(args) :

    ## define the app
    app = QApplication(args)
    ## define the app
    win =  QMainWindow()
    ## show the window
    win.show()
    ## create a button
    button = canvasButton()
    ## set the button on the center of the window
    win.setCentralWidget(button)
    ## execute the app
    sys.exit(app.exec_())

if __name__ == "__main__" :
    print("execution of the program ....")
    main(sys.argv)