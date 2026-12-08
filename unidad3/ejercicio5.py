#ejemplo con x crear un archivo nuevo, si el archivo
#ya existe se genera un error
try:
    with open("asistentes.txt","x", encoding="utf-8") as archivo:
        archivo.write("hola queridos alumnos del 304\n")
        archivo.write("es un placer programar con ustedes")
        print("archivo creado")
except FileExistsError:
    print("el archivo ya existe")