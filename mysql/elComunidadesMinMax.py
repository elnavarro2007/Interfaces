



import mysql.connector

from ejComunidadesMinMax import Ui_MainWindow
from PyQt6.QtWidgets import QMainWindow, QApplication, QTableWidgetItem





class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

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

        self.pushButton.clicked.connect(self.cargarDatos)

    def cargarDatos(self):
        val1 = self.lineEdit.text()
        val2 = self.lineEdit_2.text()
        


        self.cursor2 = self.con.cursor()
        sql = "select * from capitales where población>%s and población<%s"
        
        # pasar los parametros para los %s 
        self.cursor2.execute(sql,(int(val1) ,int(val2)))
        columnas = [desc[0] for desc in self.cursor2.description]
        self.resultado = self.cursor2.fetchall()

        self.tableWidget.setColumnCount(len(columnas))
        self.tableWidget.setRowCount(len(self.resultado))
        self.tableWidget.setHorizontalHeaderLabels(columnas)


        for fila,registro in enumerate(self.resultado):
            for col,valor in enumerate(registro):
                texto = "" if valor is None else str(valor)
                item = QTableWidgetItem(texto)
                self.tableWidget.setItem(fila,col,item)

        #self.setCentralWidget(self.tableWidget)




        #print(provincia)
        #print(autonomia)
        #print(poblacion)








app = QApplication([])




ventana = MainWindow()
ventana.show()
app.exec()