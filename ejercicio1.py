print("CALCULADORA DE PORCENTAJE")

try:
    precio=int(input("Ingrese el precio: "))
except:
    print("Error! Debe ingresar un número entero")

try:
    Descuento=int(input("Ingrese el descuento: "))
except:
    print("Error! Debe ingresar un número entero")

porcentaje_descuento=(precio*Descuento)/100
precio_final = precio -porcentaje_descuento

print("Precio:",precio)
print("Descuento:",Descuento)
print("Precio Final:",precio_final)