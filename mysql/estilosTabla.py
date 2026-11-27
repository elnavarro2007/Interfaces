import sys

import mysql.connector


from PyQt6.QtWidgets import QMainWindow, QApplication, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget

from Ej1 import Ui_MainWindow





class MainWindow(QMainWindow):
    def __init__(self):
        super(MainWindow,self).__init__()
        self.contador = 1
        self.setWindowTitle("Conectar BD")


        try:
            self.con = mysql.connector.connect(
                host = "localhost",
                port="3306",
                user="root",
                password="1234",
                database="capitales",
            )
        except mysql.connector.Error as error:
            print(error)


        self.tabla = QTableWidget()
        self.contenedor = QVBoxLayout()
        self.contenedor.addWidget(self.tabla)


        widget = QWidget()
        widget.setLayout(self.contenedor)



        self.cargarDatos()
        
        

        
    def cargarDatos(self):
        
        cursor = self.con.cursor()
        sql = "select * from capitales"
        cursor.execute(sql)
        columnas = [desc[0] for desc in cursor.description]
        self.resultado = cursor.fetchall()

        self.tabla.setColumnCount(len(columnas))
        self.tabla.setRowCount(len(self.resultado))
        self.tabla.setHorizontalHeaderLabels(columnas)


        for fila,registro in enumerate(self.resultado):
            for col,valor in enumerate(registro):
                texto = "" if valor is None else str(valor)
                item = QTableWidgetItem(texto)
                self.tabla.setItem(fila,col,item)

        self.setCentralWidget(self.tabla)
        

        self.provincia = self.resultado[self.contador]
        self.autonomia = self.resultado[self.contador]
        self.poblacion = self.resultado[self.contador]

        #print(provincia)
        #print(autonomia)
        #print(poblacion)






    

    





app = QApplication(sys.argv)



ventana = MainWindow()
ventana.show()
app.exec()