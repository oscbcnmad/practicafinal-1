import oracledb
from models import hospital as models

class ServiceHospital:
    def __init__(self):
        self.connection = oracledb.connect(user="system", password="oracle", dsn="LOCALHOST/FREEPDB1")

        #Método para tomar datos identificativos de un hospital
    def getHospital(self,nombre):
        cursor = self.connection.cursor()
        sql = "select HOSPITAL_COD, NOMBRE from HOSPITAL where NOMBRE like '%' || :nom || '%'"
        cursor.execute(sql,(nombre,))
        row = cursor.fetchone()
        hcod = row[0]
        cursor.close()
        return hcod