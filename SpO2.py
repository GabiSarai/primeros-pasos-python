SpO2 = int(input("hola!! ingrese su porcentaje de saturacion de oxigeno: "))
Sint = str(input("presenta algun sintoma respiratorio? coloque s o n: "))
if SpO2 < 90 or (SpO2 < 94 and Sint == "s"):
    print("Alerta critica: evaluar oxigenoterapia")
elif 90 <= SpO2 <= 94 and Sint == "n":
    print("Observacion: repetir medicion en 15 minutos")
elif SpO2 >= 95 and Sint == "n":
    print("Rango normal")
else:
    print("Lectura fuera de rango o combinacion no clasificada")
