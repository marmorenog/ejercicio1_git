print("PROMEDIO DE NOTAS")

try:
    while True:
     notas=int(input("Ingrese notas: "))
     if notas>=1:
        break
     else:
        print("Debe ingresar notas mayor o igual a 1")
except:
    print("Error! Ingrese números")