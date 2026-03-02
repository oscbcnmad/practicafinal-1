import oracledb
from models import plantilla as models

class ServicePlantilla:
    def __init__(self):
        self.connection = oracledb.connect(user="system", password="oracle", dsn="LOCALHOST/FREEPDB1")

        #Método para recuperar los datos de la plantilla
    def getPlantillaHospital(self,hcod):
        cursor = self.connection.cursor()
        sql = "select EMPLEADO_NO, APELLIDO, FUNCION, SALARIO, HOSPITAL_COD from PLANTILLA where HOSPITAL_COD = :hcd"
        cursor.execute(sql,(hcod,))
        listaPlantilla = []
        for row in cursor:
            plantilla = models.Plantilla()
            plantilla.empleadoNo = row[0]
            plantilla.apellido = row[1]
            plantilla.funcion = row[2]
            plantilla.salario = row[3]
            plantilla.hospitalCod = row[4]
            listaPlantilla.append(plantilla)
        cursor.close()
        return listaPlantilla