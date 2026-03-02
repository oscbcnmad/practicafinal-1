from services import service01plantilla as servicesp
from services import service02hospital as servicesh

#Creamos nuestro servicio de Oracle
servicep = servicesp.ServicePlantilla()
serviceh = servicesh.ServiceHospital()

#Solicitamos el nombre del hospital
print("Introduzca un nombre de hospital:  ")
nomhosp = input()

#Tomamos el código del hospitalg
hospcod = serviceh.getHospital(nomhosp)
print (f"cod hosp... {hospcod}")

#Mostramos los datos de la plantilla
print(f"-------Listado de la plantilla del hospital: {nomhosp} --------")
print("IDEMPLEADO  APELLIDO   FUNCIÓN   SALARIO  IDHOSPITAL")
lista = servicep.getPlantillaHospital(hospcod)
for d in lista:
    print(f"{d.empleadoNo} - {d.apellido} - {d.funcion} - {d.salario} - {d.hospitalCod}")