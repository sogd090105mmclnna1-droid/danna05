"""intentar eliminar un archivo y avisa si el archivo existe"""
import os 
try:
    #busca el archivo en la carpeta de trabajo
    #he intenta eliminarlo
    os.remove("borrador.txt")
except FileExistsError :
    print("el archivo ya no existe")
       print("Danna la mas 67")