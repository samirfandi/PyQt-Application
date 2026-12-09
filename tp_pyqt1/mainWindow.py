import sys
from PyQt5.QtWidgets import QMainWindow, QApplication, QAction, QTextEdit, QFileDialog, QMessageBox
from PyQt5.QtGui import QIcon 
from PyQt5.QtCore import QFile, QTextStream, QIODevice

class MainWindow(QMainWindow) :
	def __init__(self) :
		super().__init__()

		## récuperer le menuBar
		menuBar = self.menuBar()

		## creer la bare d'outils
		toolBar = self.addToolBar("Tools")
	
		## creer un menu
		menuFichier = menuBar.addMenu("File")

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

		## connecter l'action au slot openFile
		actionSave.triggered.connect(self.saveFile)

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

		## connecter l'action au slot openFile
		actionQuit.triggered.connect(self.QuitFile)
		######################################################################


		## text edit
		self.textEdit = QTextEdit()
		## centrer le widget
		self.setCentralWidget(self.textEdit)


		## status bar
		self.statusBar().showMessage("Application ready ")

###################################################################### open
	def openFile(self) :
		print ("actionOpen has been triggered !")
		
		### instance dialog
		### dialog = QFileDialog(self)

		### display dialog
		(filename, selected_filter) = QFileDialog.getOpenFileName(self,"select a file","","Tous les fichiers (*)")

		if filename :
			print ("filename : ", filename)

			# Read the file content
			file = QFile(filename)
			file.open(QIODevice.ReadOnly)
			stream = QTextStream(file)

			# dispaly the content
			content = stream.readAll()
			self.textEdit.setHtml(content)

			# closing the file
			file.close()
		else :
			print ("Open operation cancelled.")

		

############################################################ save
	def saveFile(self) :
		print ("actionSave has been triggered !")

		filename, selected_filter = QFileDialog.getSaveFileName(self,"Save File","","All Files (*)")

		if filename:
			print("Selected file:", filename)

			# open file
			file = QFile(filename)
			file.open(QIODevice.WriteOnly)

			# stream
			stream = QTextStream(file)

			# get content
			content = self.textEdit.toHtml()

			# write the content into the file
			stream << content

			# close the file
			file.close()
		else:
			print("Save operation cancelled.")
	
	def QuitFile(self) :
		print ("actionQuit has been triggered !")

		msg = QMessageBox(self)
		msg.setWindowTitle("Quit Application")
		msg.setText("Are you sure you want to quit?")
		msg.setIcon(QMessageBox.Question)

		msg.setStandardButtons(QMessageBox.Yes | QMessageBox.No)

		msg.setDefaultButton(QMessageBox.No)

		result = msg.exec_()

		if result == QMessageBox.Yes:
			QApplication.quit()
		else:
			print("Quit operation cancelled.")



def main(args) :

	print("les arguments sont :", args)
	app = QApplication(args)
	win = MainWindow()
	win.show()
	sys.exit(app.exec_())

	

if __name__ == "__main__":
	print("execution du programme")
	main(sys.argv)
