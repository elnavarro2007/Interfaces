
#Poner todo esto y no confudir el archivo .py

import sys
from PyQt6.QtWidgets import QApplication, QMainWindow
from vista.ejProductos import Ui_MainWindow
from controlador.controlador_productos import Controller

class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super(MainWindow,self).__init__()
        self.setupUi(self)
        self.show()

app = QApplication([])
ventana = MainWindow()
controlador = Controller(ventana)
ventana.show()
app.exec()



