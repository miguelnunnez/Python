print("calculadora de comisiones (13%)")
nombre_vendedor= input("Nombre:")
ventas_texto = input("total de tus ventas este mes $$:")
ventas_numero= float(ventas_texto)
porcentaje_comision=7
comision_exacta=ventas_numero*porcentaje_comision/100
comision_final=round(comision_exacta,3)
print(f"Hola {nombre_vendedor}, tus comisiones de este mes son: ${comision_final}")


