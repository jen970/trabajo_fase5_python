# ==========================================
# ESTUDIANTE: Jennifer.Jimenez 
# GRUPO:213022_698
# FASE 5: EVALUACIÓN FINAL - POA
# TEMÁTICA: MATRICES, REPETICIÓN Y FUNCIONES
# ==========================================

# Primero, preparamos la matriz que servirá como nuestro catálogo principal. 
# En ella guardamos la información organizada por columnas: el nombre de la 
# producción, el año en que se estrenó, su nota del 1 al 10 y el género.
videoteca = [
    ["El Juego del Calamar", 2021, 9, "Drama / Suspenso"],
    ["La Purga", 2018, 7, "Terror / Acción"],
    ["La Hacha", 2020, 6, "Terror / Slasher"],
    ["19 Otra Vez", 2021, 8, "Fantasía / Romance"],
    ["Mal de Ojo", 2022, 7, "Terror / Misterio"],
    ["Demon Slayer", 2019, 10, "Anime / Acción"],
    ["Attack on Titan", 2013, 10, "Anime / Drama"]
]


# Aquí definimos la función que se encargará de hacer todo el trabajo pesado.
# Su objetivo es recibir el catálogo completo junto con los filtros elegidos,
# para luego contar cuántos títulos logran pasar ambas condiciones.
def contar_titulos_populares(matriz_peliculas, umbral_calificacion, anio_limite):
    """
    Esta función hace un recorrido completo por nuestro catálogo. Revisa cada
    registro de manera individual y va sumando las que cumplen con los requisitos.
    """
    # Empezamos el conteo desde cero antes de revisar la lista
    conteo_total = 0
    
    # ESTRUCTURA DE REPETICIÓN: Recorreremos las matrices una por una
    for pelicula in matriz_peliculas:
        # Extraemos el año y la calificación de la posición que les corresponde 
        # dentro de la lista actual para poder compararlos de manera directa.
        anio_pelicula = pelicula[1]          
        calificacion_pelicula = pelicula[2]    
        
        # Evaluamos si la película actual supera o iguala los dos límites al mismo tiempo.
        # Si pasa el filtro, aumentamos nuestro contador en una unidad.
        if calificacion_pelicula >= umbral_calificacion and anio_pelicula >= anio_limite:
            conteo_total += 1 
            
    # Al terminar de revisar todo, devolvemos la cantidad final acumulada
    return conteo_total


# En esta sección inicia la ejecución en consola. Nos encargamos de pedirle
# los datos al usuario y aplicar un control para evitar que el programa falle 
# en caso de que se escriban letras en lugar de números.
print("==================================================================")
print("              CONFIGURACIÓN DEL FILTRO DE BÚSQUEDA                ")
print("==================================================================")

# Abrimos un bucle infinito que solo se detendrá cuando la nota sea válida y esté en el rango correcto.
while True:
    try:
        calificacion_minima = int(input("¿Cuál es la calificación mínima que buscas? (1-10): "))
        if 1 <= calificacion_minima <= 10:
            break  
        else:
            print("[Aviso] La nota debe estar en el rango de 1 a 10. Inténtalo de nuevo.")
    except ValueError:
        print("[Error] Eso no es un número. Por favor, escribe un número entero.")

print("------------------------------------------------------------------")

# De la misma manera, nos aseguramos de recibir un año coherente antes de avanzar.
while True:
    try:
        anio_limite_busqueda = int(input("¿A partir de qué año de estreno te interesa buscar?: "))
        if 1800 <= anio_limite_busqueda <= 2026:
            break  
        else:
            print("[Aviso] Por favor, introduce un año de estreno real (ej. 2015).")
    except ValueError:
        print("[Error] Formato incorrecto. Escribe el año solo con números.")


# Con las entradas del usuario completamente aseguradas y limpias, mandamos
# a llamar a nuestra función para que procese el catálogo con estos filtros.
total_cumplen = contar_titulos_populares(videoteca, calificacion_minima, anio_limite_busqueda)


# Por último, le damos estructura visual a la consola para entregar los resultados
# de una manera ordenada, clara y fácil de interpretar a primera vista.
print("\n==================================================================")
print("              RESULTADOS DEL BUSCADOR DE SERIES                   ")
print("==================================================================")
print(f"Buscando series con calificación mayor o igual a: {calificacion_minima}")
print(f"Estrenadas desde el año: {anio_limite_busqueda}")
print("------------------------------------------------------------------")
print(f"Total de títulos encontrados que cumplen los criterios: {total_cumplen}")
print("==================================================================")