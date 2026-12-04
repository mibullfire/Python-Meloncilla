"""
Ejercicio 19: imprime lo que calculan tus funciones y el resultado esperado.
(Necesita parsea_episodio implementada en series_tv.py)
"""
from datetime import date

from comun import S1, S2, S3, S4, S5, SERIES, serie_con_fecha, titulo, mostrar
import ejercicio_19 as ej

titulo("Ejercicio 19")
mostrar("a) episodios_por_temporada(Viaje en el Tiempo)",
        lambda: dict(ej.episodios_por_temporada(S1)),
        {1: ['1x01-El Portal', '1x02-El Experimento'],
         2: ['2x01-El Cambio', '2x02-El Dilema Temporal', '2x03-El Confrontamiento Final']})
mostrar("b) serie_mas_episodios_por_num_temporadas",
        lambda: ej.serie_mas_episodios_por_num_temporadas(SERIES), {1: S2, 2: S5, 3: S3})
ejemplo = [serie_con_fecha("A", date(2022, 7, 20)), serie_con_fecha("B", date(2022, 8, 5)),
           serie_con_fecha("C", date(2022, 10, 5))]
mostrar("c) media_dias_entre_lanzamientos (ejemplo del enunciado: 20/7, 5/8, 5/10 de 2022)",
        lambda: ej.media_dias_entre_lanzamientos(ejemplo), 38.5)
mostrar("c) media_dias_entre_lanzamientos(SERIES)  (lista desordenada; diferencias 16, 426, 493, 111)",
        lambda: ej.media_dias_entre_lanzamientos(SERIES), 261.5)
