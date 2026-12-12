celulas = 120
ciclo = 0

while celulas <= 10000 and ciclo < 10:
    ciclo += 1
    celulas *= 2
    print("ciclo", ciclo, "celulas", celulas)
    if celulas > 10000:
        print("Fase estacionaria / limite de placa alcanzado")
        break

print("ciclos completados:", ciclo, ",", "poblacion celular final:", celulas)
