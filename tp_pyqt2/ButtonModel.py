




class ButtonModel :

    idle = 1
    hover = 2
    pressIn = 3 
    pressOut = 4

    def __init__(self) :
        self.state = ButtonModel.idle
    
    def enter(self) :
        ## idle >> hover
        self.state = ButtonModel.hover
    
    def mousePress(self) :
        ## hover >> press
        self.state = ButtonModel.pressIn
    
    def mouseRelease(self) :
        ## pressIn >> pressOut
        self.state = ButtonModel.pressOut
    
    def release(self) :
        ## pressOut >> idle
        self.state = ButtonModel.idle
