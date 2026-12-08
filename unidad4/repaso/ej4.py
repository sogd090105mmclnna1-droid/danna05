"""---danna itzel soledad gonzalez---"""
def convertir_cm_a_metros(texto):
    try:
        cm = float(texto)
    except ValueError:
        print("dato no valido")
    else:
        metros = cm / 100
        print(f"{metros}")
    finally:
        print("fin del intento")


convertir_cm_a_metros("250")
convertir_cm_a_metros("dos")