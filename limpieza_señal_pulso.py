lecturas_bpm = [0, 72, 75, 74, 78, 76, 73, 240]

lecturas_limpia = lecturas_bpm[1:-1]
lecturas_limpia[3] = 77

suma = 0

for valor in lecturas_limpia:
    suma += valor
    
prom = suma/len(lecturas_limpia)
print("sus lecturas limpias son:", lecturas_limpia)
print("el promedio de las lecturas es de:", prom)
