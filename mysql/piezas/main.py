from PyQt6.QtWidgets import QApplication

# no distingue minusculas y mayusculas
from Vista.ventana import MainWindow
from Controlador.piezas_controlador import Controller





app = QApplication([])
ventana = MainWindow()
controlador = Controller(ventana)
ventana.show()
app.exec()