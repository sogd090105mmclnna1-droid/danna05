#solicitamos el dato cliente
cliente=input("nombre").strip()
#solicitamos el dato cliente
cantidad=int(input ("cantidad"))
#solicitamos el dato cliente
precio=float(input("precio por unidad:"))
#calculamos el subtotal
subtotal=precio*cantidad
#mostramos el subtotal
print(f"{cliente}|subtotal|{subtotal:.2f}")
