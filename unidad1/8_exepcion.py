#Ejemplo 1 sin manejo de exepciones
try:
    numero1=float(input("ingresa el primer numero"))
    numero2=float(input("ingresa el sugundo numero"))
    resultado=numero1/numero2
    print(resultado)
except ZeroDivisionError:
    print("Error:No se puede dividir un numero entre cero")
except ValueError:
    print("Error:No se puede introducir letras")