print("MENÚ DE CAJERO AUTOMÁTICO")

menu="""1. Consultar saldo
2. Depositar dinero
3. Girar dinero
4. Salir"""
saldo=100000
monto_deposito=0
while True:
    print(menu)
    opc=input("Selecciona una opción: ")
    if opc=="1":
        print("CONSULTAR SALDO")
        print("$",saldo+monto_deposito-monto_girar)

    elif opc=="2":
        print("DEPOSITAR SALDO")
        try:
            monto_deposito=int(input("Monto a depositar: "))
            print("Depósito realiazado")
            print("Saldo actual:$",saldo_actual)
            saldo_actual=monto_deposito+saldo-monto_girar
            if monto_deposito>=1:
                break
            else:
                print("El monto debe ser mayor a 0")
        except:
            print("Error! Debe ingresar número!!")
    elif opc=="3":
        print("GIRAR DINERO")
        try:
            monto_girar=int(input("Monto a girar: "))
            print("Giro Realizado")
            print("Saldo actual:$",saldo_actual)
            saldo_actual=monto_deposito+saldo-monto_girar
            if monto_girar>=1:
                break
            else:
                print("El giro debe ser mayor a 0")
        except:
            print("Error! Debe ingresar número!!")


    elif opc=="4":
        print("Gracias, por utilizar el cajero!!")
        break
    else:
        print("Error!, Debe ingresar una opción (1-4)")