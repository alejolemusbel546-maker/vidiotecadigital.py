# ===============================
# Luis Alejandro Valencia Lemos
# Grupo: 213022_623
# programa: ingieneria de sistemas
# código fuente: autoria propia
# ===============================

#matriz del catalogo:
catalogo = [
    ["El padrino", 1972, 9.2, "crimen"],
    ["sueño de fuga", 1994, 9.3, "drama"],
    ["Rango", 2011, 7.3, "infantil"],
    ["crimen perfecto", 2007, 7.8, "crimen"],
    ["Batman: el caballero de la noche", 2008, 9.1, "accion"],
    ["Oppenheimer", 2023, 8.5, "drama"],
    ["El bueno, el malo y el feo",1966, 8.8, "western"],
    ]

#funcion cantidad de titulos que cumplan con los criterios
def contar_titulos_populares(
    matriz: list, calificacion_minima: float, anio_limite: int
)-> tuple[int, list[str]]:
  contador = 0
  titulos_cumplen = []

  for pelicula in matriz:
      titulo = pelicula[0]
      anio_lanzamiento = pelicula[1]
      calificacion = pelicula[2]

      #logica del negocio
      if calificacion >= calificacion_minima and anio_lanzamiento >= anio_limite:
         contador += 1
         titulos_cumplen.append(titulo)

  return contador, titulos_cumplen

    # ejecucion y salida
umbral_calificacion = 8.5
anio_minimo = 1997

total, titulos = contar_titulos_populares(
    catalogo, umbral_calificacion, anio_minimo
)

print(
    f"Total de titulos con calificacion >= {umbral_calificacion}"
    f" y año >= {anio_minimo}: {total}"
    )
print("Titulos que cumplen:",",".join(titulos))
















          
