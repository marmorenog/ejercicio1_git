print("MENÚ DE CAJERO AUTOMÁTICO")

menu="""1. Consultar saldo
2. Depositar dinero
3. Girar dinero
4. Salir"""

while True:
    print(menu)
    opc=input("Ingrese opción: ")
    if opc=="1":
        pass
    elif opc=="2":
        pass
    elif opc=="3":
        pass
    elif opc=="4":
        print("Gracias, por utilizar el cajero!!")
        break
    else:
        print("Error!, Debe ingresar una opción (1-4)")