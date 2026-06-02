print("MENÚ DE CAJERO AUTOMÁTICO")

menu="""1. Consultar saldo
2. Depositar dinero
3. Girar dinero
4. Salir"""

while True:
    print(menu)
    opc=input("Selecciona una opción: ")
    if opc=="1":
        print("CONSULTAR SALDO")
    elif opc=="2":
        print("DEPOSITAR SALDO")
        try:
            monto=int(input("Monto a depositar: "))
            if monto>=1:
                break
            else:
                print("El monto debe ser mayor a 0")
        except:
            print("Error! Debe ingresar número!!")
    elif opc=="3":
        print("GIRAR DINERO")
    elif opc=="4":
        print("Gracias, por utilizar el cajero!!")
        break
    else:
        print("Error!, Debe ingresar una opción (1-4)")