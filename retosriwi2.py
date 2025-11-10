# Cine -LA ESTRELLA-

while True:
   print("bienvenido a nuestro cine LA ESTRELLA.")
   print("Recuerda que si en dado caso quieres abandonar nuestra app\n Ingresa la palabra (SALIR)")
   edad = input("Ingresa la edad: ")
   if edad == "salir":
      print("Gracias por usar nuestra app CINE LA ESTRELLA")
      break

   try:
      edad = int(edad)
   except ValueError:
      print("Ingresa solamente numeros...")

   if edad <0:
      print("Error: Opcion no valida...")
   elif edad <=5:
      print("La entrada es gratis...")
   elif edad <=11:
      print("El valor de la entrada es de $5.000")
   elif edad <=59:
      print("El valor de la entrada es de $8.0000")
   else:
      print("Descuento adulto mayor $4.000") 