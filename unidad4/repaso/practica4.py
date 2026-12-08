"""---danna itzel soledad gonzalez---"""
def mostrar_temperatura(texto):
    try:
        grados = float(texto)
    except ValueError:
        print("temperatura invalida")
    else:
        print(f"temperatura: {grados:.1f} °c")

mostrar_temperatura("22.5")
mostrar_temperatura("frio")