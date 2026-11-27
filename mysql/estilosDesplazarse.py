import mysql.connector

from Ej1 import Ui_MainWindow
from PyQt6.QtWidgets import QMainWindow, QApplication





class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super(MainWindow,self).__init__()
        self.setupUi(self)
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

        self.pushButton_3.clicked.connect(self.actualizar1)  
        self.pushButton_2.clicked.connect(self.actualizar2)  


        self.cargarDatos()
        
        

        
    def cargarDatos(self):
        
        cursor = self.con.cursor()
        sql = "select * from capitales"
        cursor.execute(sql)
        self.resultado = cursor.fetchall()

        

        self.provincia = self.resultado[self.contador]
        self.autonomia = self.resultado[self.contador]
        self.poblacion = self.resultado[self.contador]

        #print(provincia)
        #print(autonomia)
        #print(poblacion)

        self.lineEdit.setText(self.provincia[0])
        self.lineEdit_2.setText(self.autonomia[1])
        self.lineEdit_3.setText(str(self.poblacion[2]))

    def actualizar1(self):
        self.contador += 1


        self.provincia = self.resultado[self.contador]
        self.autonomia = self.resultado[self.contador]
        self.poblacion = self.resultado[self.contador]

        self.lineEdit.setText(self.provincia[0])
        self.lineEdit_2.setText(self.autonomia[1])
        self.lineEdit_3.setText(str(self.poblacion[2])) 
        if self.contador == 52 : 
            self.contador= 0

    def actualizar2(self):
        self.contador -= 1


        self.provincia = self.resultado[self.contador]
        self.autonomia = self.resultado[self.contador]
        self.poblacion = self.resultado[self.contador]

        self.lineEdit.setText(self.provincia[0])
        self.lineEdit_2.setText(self.autonomia[1])
        self.lineEdit_3.setText(str(self.poblacion[2]))   


    

    





app = QApplication([])



ventana = MainWindow()
ventana.show()
app.exec()