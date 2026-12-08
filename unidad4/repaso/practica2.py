"""---danna itzel soledad gonzalez---"""
for texto in ("12", "doce"):
    print(f"entrada: {texto}")
    try:
        numero =int(texto)
        print(f"convertido: {numero}")
    except ValueError:
        print("no se puedo convertir")
    print("fin de intento")