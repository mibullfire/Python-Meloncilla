"""
Ejercicio 22: imprime lo que calculan tus funciones y el resultado esperado.
(Necesita parsea_episodio implementada en series_tv.py)
"""
from datetime import date

from comun import S1, S2, S3, S4, S5, SERIES, serie_con_fecha, titulo, mostrar
import ejercicio_22 as ej

titulo("Ejercicio 22")
mostrar("a) total_episodios_por_anyo",
        lambda: dict(ej.total_episodios_por_anyo(SERIES)), {2023: 11, 2020: 7, 2021: 1})
mostrar("b) episodio_titulo_mas_largo_por_temporada(Viaje en el Tiempo)",
        lambda: ej.episodio_titulo_mas_largo_por_temporada(S1),
        {1: 'El Experimento', 2: 'El Confrontamiento Final'})
mostrar("b) episodio_titulo_mas_largo_por_temporada(Médicos)",
        lambda: ej.episodio_titulo_mas_largo_por_temporada(S3),
        {1: 'Urgencias', 2: 'Guardia', 3: 'Final'})
ejemplo = [serie_con_fecha("A", date(2022, 7, 20)), serie_con_fecha("B", date(2022, 8, 5)),
           serie_con_fecha("C", date(2022, 10, 5))]
mostrar("c) menor_periodo_entre_lanzamientos (ejemplo del enunciado: 20/7, 5/8, 5/10 de 2022)",
        lambda: ej.menor_periodo_entre_lanzamientos(ejemplo), 16)
mostrar("c) menor_periodo_entre_lanzamientos([S1, S4, S5])  (lista desordenada)",
        lambda: ej.menor_periodo_entre_lanzamientos([S1, S4, S5]), 111)
