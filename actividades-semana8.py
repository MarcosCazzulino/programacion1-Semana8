# Programa para registrar temperaturas de la semana
def cargar_temperaturas():
    temps = [] # cambio a lista porque no es modificable
    for i in range(1, 8): # Modifico el rango, empezando en 1
        t = int(input(f"Ingresar temperatura del día {i}: ")) # Uso f string y parseo el resultado a int
        temps.append(t)
    temps = tuple(temps) # Convierto a tupla
    return temps

def calcular_estadisticas(lista):
    maximo = max(lista)
    minimo = min(lista)
    promedio = sum(lista) / len(lista)
    return (maximo, minimo, promedio)

def mostrar_resultados(resultados):
    maximo, minimo, promedio = resultados
    print(f"\nMáxima: {maximo}°") # Uso f string en las 3 líneas
    print(f"Mínima: {minimo}°")
    print(f"Promedio: {promedio}°\n")

def mostrar_dias_recursivo(lista, i=0):
    if i == len(lista): # Cambio operador > por ==
        return
    print(f"Día {i+1}: {lista[i]}°") # Uso f string por estética
    mostrar_dias_recursivo(lista, i+1)

# Programa principal

temperaturas = cargar_temperaturas() # Faltaba agregar los paréntesis de la función
estadisticas = calcular_estadisticas(temperaturas)
mostrar_resultados(estadisticas)
mostrar_dias_recursivo(temperaturas)