#definir texto base con {}
plantilla="{}|subtotal|{:.2f}"
cliente="danna"
subtotal=300.60
expresion=plantilla.format(cliente,subtotal)
print(expresion)