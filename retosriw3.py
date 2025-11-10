# Solo Leveling Fit
while True:
   print("BIENVENIDO a nuestro gym Solo leveling FIT")
   print("Recuerda que si en dado caso quieres abandonar nuestra app\n Ingresa la palabra (SALIR)")

   dias_entrenados = input("¿Cuantos dias entrenaste?: ").lower()
   if dias_entrenados == "salir":
      print("Gracias por usar nuestra app de GYM para validar tus puntos...")
      break
   try:
      dias_entrenados = int(dias_entrenados)
   except ValueError:
      print("Ingresa sola mente numeros...")
      continue


   if dias_entrenados ==0:
      print("¿No entrenaste nada,que esperas?")
   elif dias_entrenados >=5:
      print("Lo hiciste super bien esta semana...")
      print("Obtienes 5 puntos para redimir")
   elif dias_entrenados >=4:
      print("¡Excelente disciplina!")
      print("ganas 1 punto de energía")
   elif dias_entrenados >=2:
      print("Bien, pero puedes dar más")
   else:
      print("No aflojes, tú puedes mejora")
