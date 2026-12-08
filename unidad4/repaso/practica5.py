"""---danna itzel soledad gonzalez---"""
def convertir(texto):
    try:
        return int(texto)
    finally:
        print("fin de la conversion")

print(convertir("8"))
try:
    convertir("ocho")
except ValueError:
    print("el codigo que llamo detecto el error")