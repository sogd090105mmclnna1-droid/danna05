#guardar el texto"teclado" en la variable producto
producto="teclado"
#declaramos la variable precio y le asignamos 83.30
precio=83.30
#declaramos la variable total 
total=precio*3
#declaramos la variable descuento
descuento=0.15
des=total*descuento
#mostramos el resultado en pantalla
print(f"{producto}:${total:.2f}")
#mostramos el resultado en pantalla con f-String y .format
print("{}:${:.2f}".format(producto,total))
print("descuento:",format(descuento,".0%"))
print("{}:${:.2f}".format(producto,des))