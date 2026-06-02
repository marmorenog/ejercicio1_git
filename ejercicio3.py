print("MENÚ DE CAJERO AUTOMÁTICO")

menu="""1. Consultar saldo
2. Depositar dinero
3. Girar dinero
4. Salir"""
saldo_actual=100000
monto_deposito=0
monto_girar=0
while True:
    print(menu)
    opc=input("Selecciona una opción: ")
    if opc=="1":
        print("CONSULTAR SALDO")
        print("$",saldo_actual)

    elif opc=="2":
        print("DEPOSITAR SALDO")
        while True:
            try:
                monto_deposito=int(input("Monto a depositar: "))
                if monto_deposito>=1:
                    saldo_actual=monto_deposito+saldo_actual-monto_girar
                    print("Depósito realiazado")
                    print("Saldo actual:$",saldo_actual)
                    break
                else:
                    print("El monto debe ser mayor a 0")
            except:
                print("Error! Debe ingresar número!!")
    elif opc=="3":
        print("GIRAR DINERO")
        if monto_girar<=saldo_actual:
            saldo_actual=saldo_actual-monto_girar
            while True:
                try:
                    monto_girar=int(input("Monto a girar: "))
                    if monto_girar>=1:
                        saldo_actual=monto_deposito+saldo_actual-monto_girar
                        print("Giro Realizado")
                        print("Saldo actual:$",saldo_actual)
                        
                        break
                    else:
                        print("El giro debe ser mayor a 0")
                except:
                    print("Error! Debe ingresar número!!")
        else:
            print("Saldo insuficiente")


    elif opc=="4":
        print("Gracias, por utilizar el cajero!!")
        break
    else:
        print("Error!, Debe ingresar una opción (1-4)")