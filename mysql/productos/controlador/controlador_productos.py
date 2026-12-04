
from PyQt6.QtWidgets import QMessageBox

from PyQt6.QtWidgets import QMainWindow
from vista.ejProductos import Ui_MainWindow
from modelo.productosDB import (
    obtener_productos,
    obtener_categoria,
    obtener_marca
)

class Controller:

    def __init__(self,v):
        
        self.ventana = v
        
       

        self.indice = 0
        self.cargar_combobox1()
        self.cargar_combobox2()
        self.cargar_datos_db()
        #self.importe()
        #self.importeIVA()


        self.ventana.pushButton.clicked.connect(self.primero)

        self.ventana.pushButton_2.clicked.connect(self.ant)
        self.ventana.pushButton_3.clicked.connect(self.sig)
        self.ventana.pushButton_4.clicked.connect(self.ult)
        

    def cargar_datos_db(self):
        self.resultado = obtener_productos()

        if self.resultado:
            self.indice = 0
            self.mostrar_registros()

    def mostrar_registros(self):
        print(self.resultado[self.indice][0])
        self.ventana.lineEdit.setText(str(self.resultado[self.indice][0])) 
        self.ventana.lineEdit_2.setText(self.resultado[self.indice][1])      
        self.ventana.lineEdit_3.setText(str(self.resultado[self.indice][2]))
        self.ventana.lineEdit_4.setText(str(self.resultado[self.indice][3]))
        self.ventana.comboBox.setCurrentIndex(self.resultado[self.indice][4]-1)
        self.ventana.comboBox_2.setCurrentIndex(self.resultado[self.indice][5]-1)

        importe = int(self.resultado[self.indice][2]) * int(self.resultado[self.indice][3])
        self.ventana.lineEdit_5.setText(str(importe))
        self.ventana.lineEdit_6.setText(str(importe * 1.21))


        if self.resultado[self.indice][10] == 1:
            self.ventana.radioButton.setChecked(True)
        else:
            self.ventana.radioButton_2.setChecked(True)

        self.ventana.checkBox.setChecked(self.resultado[self.indice][6] == 1)
        self.ventana.checkBox_2.setChecked(self.resultado[self.indice][7] == 1)



    def cargar_combobox1(self):

        tipos = obtener_categoria()

        for tipo in tipos:
            self.ventana.comboBox.addItem(tipo[1])

    def cargar_combobox2(self):

        tipos = obtener_marca()

        for tipo in tipos:
            self.ventana.comboBox_2.addItem(tipo[1])


    def importe(self):
        precio = int(self.resultado[self.indice][2])
        importe = int(self.resultado[self.indice][3])
        self.importe =  precio * importe
        self.ventana.lineEdit_5.setText(str(self.importe))

    def importeIVA(self):
        

        precio = int(self.resultado[self.indice][2])
        importe = int(self.resultado[self.indice][3])
        self.importe =  (precio * importe)*1.21 
        self.ventana.lineEdit_6.setText(str(self.importe))

    def primero(self):
        self.indice=0
        self.mostrar_registros()

    def ant(self):
        self.indice-=1
        if self.indice>0:
            self.mostrar_registros()
        else:
            msg=QMessageBox()
            msg.setWindowTitle("Aviso")
            msg.setText("Ya no hay más registros")
            msg.exec()

    def sig(self):
        self.indice+=1
        if self.indice<len(self.resultado):
            self.mostrar_registros()
        else:
            msg=QMessageBox()
            msg.setWindowTitle("Aviso")
            msg.setText("Ya no hay más registros")
            msg.exec()

    def ult(self):
        self.indice=(len(self.resultado)-1)
        self.mostrar_registros()
