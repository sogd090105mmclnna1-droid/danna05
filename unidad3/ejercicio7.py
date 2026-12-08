"""demuestra como crear, verificar y eliminar un archivo de prueba"""
import os 
from tempfile import TemporaryDirectory 
#crear una carpeta templorar que se limpia al sali  del bloque with
with TemporaryDirectory() as carpeta:
    #construye la ruta de borrador.txt dentro de la carpeta temporal
    ruta=os.path.join(carpeta,"borrador.txt")
    #el modo x craer un nuevo archivo y evita sobreescrivirlo
    with open(ruta,"x", encoding="utf-8") as archivo:
        archivo.write("prueba de aliminacion")
    #exist() comprueba si la ruta existe e isfile() comprueba
    #si el archivo existe
    print("existe", os.path.exists(ruta))
    print("es archivo", os.path.isfile(ruta))
    #el bloque with open() ya cerro el archivo ahora ya se puede eliminar 
    os.remove(ruta)
    print("aun existe", os.path.exists(ruta))