#DANNA ITZEL SOLEDAD GONZALEZ
def calcular_promedio(numero1,numero2,numero3):
    promedio=(numero1+numero2+numero3)

    if promedio >10:
        raise ValueError("el promedio debe ser menor a 10")
        
    return promedio

numero1=float(input("ingresa el primer numero:"))
numero2=float(input("ingresa el segundo numero:"))
numero3=float(input("ingresa el tercer numero:"))

calcular_promedio(numero1,numero2,numero3)