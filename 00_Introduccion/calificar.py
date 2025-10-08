


print("Nota de la primera evaluacion")
notaPrimera = input()
notaPrimera = int(notaPrimera)

print("Nota de la segunda evaluacion")
notaSegunda = input()
notaSegunda = int(notaSegunda)

print("Nota de la tercera evaluacion")
notaTercera = input()
notaTercera = int(notaTercera)

print("¿Es evaluación contínua?")
esContinua = input()

if esContinua == "si" :
	continua = True
else :
	continua = False
	
print("has entrgado y aprobado el trabajo? (si/no)")
trabajo = input()

#######################################################################

#Calculo de media
media = (notaPrimera + notaSegunda + notaTercera) / 3

print("La media es de", media )

#Aprovado	
if media >=9.5 or esContinua and notaSegunda>= 9 and notaTercera >= 9 :
	print("No hay que presentarse a nada")
	
	
#Se Puede Presenta
if media >=5 and media <9 or ( notaPrimera >9 and trabajo == "si"):
	print("Se puede presentar al examen final para subir nota")
	
#Se deve Presentar
if media >2 and media <5  : 
	if trabajo == "si" :
		print("Se deve presemrat al examen final para y la nota de dicho examen será la del curso")
	else:
		print("Puedes presentarte y si apruevas el examen tu nota sera maxima un 5")

#Suspenso catastrofico 
if media <2 and trabajo = "no" :
	print("No se puede presentar al examen final. La asignatura ya esta suspendida")


