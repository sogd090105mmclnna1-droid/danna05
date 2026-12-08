texto = input("¿cuantos boletos nesecitas?")
try:
    cantidad=int(texto)
    print(f"boletos solicitados{cantidad}")
except ValueError:
    print("escribe un numero entero")
print("fin de registro")