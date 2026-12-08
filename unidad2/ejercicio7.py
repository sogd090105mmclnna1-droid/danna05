def calcular(precio1,precio2,precio3):
    calcular = (precio1 + precio2 + precio3)
    return calcular
def calcular_iva(calcular):
    calcular_iva = (calcular * 0.16)
    return calcular_iva
def ventatotal(calcular,calcular_iva):
    ventatotal = (calcular + calcular_iva)
    return ventatotal

subtotal = calcular(100, 200, 300)
iva = calcular_iva(subtotal)
total = ventatotal(subtotal, iva)
print("Venta, subtotal:", subtotal)
print("iva:", iva)
print("venta mas iva:", total)