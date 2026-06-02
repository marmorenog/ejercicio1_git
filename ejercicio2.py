print("PROMEDIO DE NOTAS")

acum_notas=0
try:
     for x in range(3):
        while True:
            notas=float(input("Ingrese notas: "))
            if notas>=1 and notas<=7:
                acum_notas+=notas
                break
            else:
                print("Debe ingresar notas mayor o igual a 1")
except:
    print("Error! Ingrese números")

promedio=acum_notas/3
print("Promedio:",int(promedio))
if promedio>=4 :
    print("Estado: Aprobado")
else:
    print("Estado: Reprobado")