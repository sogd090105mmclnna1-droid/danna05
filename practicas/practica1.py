def crear_archivo():
    a=input("Cual es tu nombre:")
    b=input("Cual es tu grupo:")
    c=input("Cual es tu promedio:")
    try:
        with open("datos.txt","x", encoding="utf-8") as archivo:
            archivo.write(input("coloca tu nombre\n"))
            archivo.write(input("coloca tu grupo"))
            archivo.write(input("coloca tu promedio"))
            print("archivo creado")
    except FileExistsError:
        print("el archivo ya existe")
def leer_archivo():
    with open("datos.txt", "r", encoding="utf-8") as archivo:
     archivo.seek(0)
     for linea in archivo:
        print(linea.rstrip("\n"))
print("1.crear archivo")
print("2.leer  archivo")
opcion=int(input("introduce tu opcion (1/2)"))
if opcion==1:
   crear_archivo()
elif opcion != 1 or 2:
    print("ERROR, Introduce ua opcion valida")
else:
    leer_archivo()