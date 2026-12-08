"""---danna itzel soledad gonzalez---"""
def repartir(total,texto):
    try:
         return total / int(texto)
    except ValueError as error:
        print(f"escribe un entero ({error})")
    except ZeroDivisionError:
        print("debe haber al menos una persona")
    return None

# pruebas solicitadas para el ejercicio
for entrada in ("2","0","5.5"):
    print(f"aprobado con '{entrada}':")
    print(repartir(20, entrada))
    print("-"* 20)
