from PyQt6.QtWidgets import QApplication

from Vista.ventana import MainWindow
from Controlador.piezas_controlador import Controller



app = QApplication([])
ventana = MainWindow()
controlador = Controller(ventana)
ventana.show()
app.exec()