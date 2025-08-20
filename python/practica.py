def suma(x,y):

 print ("sumar dos numeros")
 return x + y 

x= int(input("Ingrese el primer numero: "))
y=int(input ("ingrese segundo nuumero:  "))
resultado = x + y

print("EL resultado es: ", resultado )

''' Ejemplo repeticiones con condicional if 
def suma(x, y):
    return x + y

while True:  # se repite infinitamente hasta que rompamos el ciclo
    x = int(input("Ingrese el primer número: "))
    y = int(input("Ingrese el segundo número: "))

    resultado = suma(x, y)
    print("El resultado es:", resultado)

    # Preguntar si quiere continuar
    otra = input("¿Quieres sumar otra vez? (s/n): ")
    if otra.lower() != "s":
        print("¡Adiós! 👋")
        break  
    '''