"""---danna itzel soledad gonzalez---"""
entrada = ("12","doce","101","25","8","3.5","1","100")
total_piezas = 0
total_aceptadas = 0

for texto in entradas:
    try:
        cantidad = int(texto)
    except ValueError:
        print("rechasada por formato")
    else:
        if 1 <= cantidad <=100:
            print("aceptada")
            total_piezas += cantidad
            entradas_aceptadas += 1
        else:
            print("rechasada por cantidad fuera de rango")
    finally:
            print("fin del intento")

print("total de piezas:", total_piezas)
print("numero de entradas aceptadas:", entradas_aceptadas)