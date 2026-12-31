import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QWidget
from PyQt5.QtCore import QRect, Qt
from PyQt5.QtGui import QColor, QPainter, QPen, QBrush, QColor
from ButtonModel import ButtonModel


class canvasButton(QWidget) :

    ## variable de classe : couleur par défaut, partagée par tous les boutons
    defaultCol = QColor(200, 200, 200)   # gris clair

    cursorOver = False

    hoverCol = QColor(100, 180, 255)
    pressCol = QColor(255, 100, 100)


    def __init__(self) :
        super().__init__()
        ## variable d'instance : bounding box de CE bouton (dimensions arbitraires)
        self.bbox = QRect(0, 0, 200, 100) # x=10, y=10, largeur=100, hauteur=50
        self.model = ButtonModel()
        self.cursorOver = False
        self.setMouseTracking(True)
            
    def mouseMoveEvent(self, event) :
        ##print("mouseMoveEvent : Mouse movement, position =", event.pos())
        
       
        self.cursorOver = self.cursorOnEllipse(event.pos())

        ##print("cursorOver = ", self.cursorOver)

        if self.cursorOver :
            self.model.enter()
        else :
            self.model.release()

        self.update()

        ##print("Current state:", self.model.state)

        super().mouseMoveEvent(event)

    
    def mousePressEvent(self, event) :
        print("action : Pressed position =", event.pos())
        super().mousePressEvent(event)
        
        if self.cursorOnEllipse(event.pos()) :
            ##print("curson is on Ellipse")
            self.model.mousePress()
        else :
            ##sprint("cursor outside of the Ellipse")
            self.model.mouseRelease()
        
        self.update()

    
    def mouseReleaseEvent(self, event) :
        ##print("mouseReleaseEvent : Released position =", event.pos())
        if not self.cursorOver :
            self.model.release()

        super().mouseReleaseEvent(event)

        self.update()
    
    def paintEvent(self, event) :

        painter = QPainter(self) 
        painter.setPen(QPen(Qt.black, 3))       


        if self.model.state == ButtonModel.idle:
            painter.setBrush(canvasButton.defaultCol)

        elif self.model.state == ButtonModel.hover:
            painter.setBrush(canvasButton.hoverCol)

        elif self.model.state == ButtonModel.pressIn:
            painter.setBrush(canvasButton.pressCol)

        elif self.model.state == ButtonModel.pressOut:
            painter.setBrush(canvasButton.hoverCol)
        
        
          # brosse : remplissage
        painter.drawEllipse(self.bbox)  


        painter.end()


        

    def cursorOnEllipse(self, point):

        # Centre de l'ellipse
        xc = self.bbox.center().x()
        yc = self.bbox.center().y()

        # Demi-largeur et demi-hauteur
        a = self.bbox.width() / 2
        b = self.bbox.height() / 2

        # Coordonnées du point
        x = point.x()
        y = point.y()

        # Vérification mathématique
        return ((x - xc)**2 / a**2 +
                (y - yc)**2 / b**2) <= 1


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