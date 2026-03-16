numero1 = input("numero1:")
numero2 = input("numero2:")

print("---MENU DE OPERACIONES---")
print("1. sumar (+)")
print("2. restar (-)")
print("3. multiplicar (*)")
print("4. dividir (/)")

Operacion_Elegida = input("Que operacion desea realizar 1-4:")

if Operacion_Elegida == "1":
    resualtado = int(numero1) + int(numero2)

if Operacion_Elegida == "2":
    resualtado = int(numero1) - int(numero2)

if Operacion_Elegida == "3":
    resualtado = int(numero1) * int(numero2)

if Operacion_Elegida == "4":
    resualtado = int(numero1) / int(numero2)


print("su resultado es:")
print (resualtado)