import sys
from PyQt5.QtWidgets import QMainWindow, QApplication, QAction, QTextEdit
from PyQt5.QtGui import QIcon 


class MainWindow(QMainWindow) :
	def __init__(self) :
		super().__init__()

		## récuperer le menuBar
		menuBar = self.menuBar()

		## creer la bare d'outils
		toolBar = self.addToolBar("Tools")
	
		## creer un menu
		menuFichier = menuBar.addMenu("Fichier")

		## creer des actions ::

		###################### Open action ################################
		## icon
		actionOpen = QAction(QIcon("open.png"),"Open", self)

		## accelerateur clavier
		actionOpen.setShortcut("Ctrl+O")

		## bulle d'aide
		actionOpen.setToolTip("Open a file ...")

		## ajouter l'action open au menu
		menuFichier.addAction(actionOpen)

		## ajouter l'action open à toolBar
		toolBar.addAction(actionOpen)

		## connecter l'action au slot openFile
		actionOpen.triggered.connect(self.openFile)

		###################### Save action ################################
		## icon
		actionSave = QAction(QIcon("save.png"),"Save", self)

		## accelerateur clavier
		actionSave.setShortcut("Ctrl+S")

		## bulle d'aide
		actionSave.setToolTip("Save ...")

		## ajouter l'action open au menu
		menuFichier.addAction(actionSave)

		## ajouter l'action open à toolBar
		toolBar.addAction(actionSave)

		###################### Copy action ################################
		## icon
		actionCopy = QAction(QIcon("copy.png"),"Copy", self)

		## accelerateur clavier
		actionCopy.setShortcut("Ctrl+c")

		## bulle d'aide
		actionCopy.setToolTip("Copy ...")

		## ajouter l'action open au menu
		menuFichier.addAction(actionCopy)

		## ajouter l'action open à toolBar
		toolBar.addAction(actionCopy)


		###################### Quit action ################################
		## icon
		actionQuit = QAction(QIcon("quit.png"),"Quit", self)

		## accelerateur clavier
		actionQuit.setShortcut("Ctrl+Q")

		## bulle d'aide
		actionQuit.setToolTip("Quit ...")

		## ajouter l'action open au menu
		menuFichier.addAction(actionQuit)

		## ajouter l'action open à toolBar
		toolBar.addAction(actionQuit)


		## text edit
		textEdit = QTextEdit()
		## centrer le widget
		self.setCentralWidget(textEdit)


		## status bar
		self.statusBar().showMessage("Application ready ")

	def openFile(self) :
		print ("actionOpen has been triggered !")
	
	def saveFile(self) :
		print ("actionSave has been triggered !")
	
	def QuitFile(self) :
		print ("actionQuit has been triggered !")



def main(args) :

	print("les arguments sont :", args)
	app = QApplication(args)
	win = MainWindow()
	win.show()
	sys.exit(app.exec_())

	

if __name__ == "__main__":
	print("execution du programme")
	main(sys.argv)
