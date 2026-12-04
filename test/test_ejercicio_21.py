"""Ejercicio 21: imprime lo que calculan tus funciones y el resultado esperado."""
from collections import Counter

from comun import S1, S2, S3, S4, S5, SERIES, titulo, mostrar, cabecera
import ejercicio_21 as ej

titulo("Ejercicio 21")
mostrar("a) Suma de valoraciones de las series no finalizadas",
        lambda: ej.apartado_a(SERIES), 7.5)
mostrar("b) Las 3 series lanzadas más recientemente",
        lambda: ej.apartado_b(SERIES), [S5, S1, S4])
mostrar("c) dc: series de Drama por año de lanzamiento",
        lambda: ej.apartado_c(SERIES), Counter({2020: 2, 2021: 1, 2023: 1}))
mostrar("d) Porcentaje de series de Drama por año  (dc = Counter({2020: 2, 2021: 1, 2023: 1}))",
        lambda: ej.apartado_d(SERIES, Counter({2020: 2, 2021: 1, 2023: 1})),
        {2020: 40.0, 2021: 20.0, 2023: 20.0})
mostrar("e) Cabecera de serie_mas_episodios_de_genero",
        lambda: cabecera(ej.serie_mas_episodios_de_genero),
        "def serie_mas_episodios_de_genero(series: list[SerieTV], genero: str) -> tuple[str, int]")
