"""Ejercicio 18: imprime lo que calculan tus funciones y el resultado esperado."""
from collections import Counter

from comun import S1, S2, S3, S4, S5, SERIES, titulo, mostrar, cabecera
import ejercicio_18 as ej

titulo("Ejercicio 18")
mostrar("a) Suma de valoraciones de las series de Drama",
        lambda: ej.apartado_a(SERIES), 15.3)
mostrar("b) Las 3 series con más episodios",
        lambda: ej.apartado_b(SERIES), [S5, S1, S3])
mostrar("c) dc: series finalizadas por año de estreno",
        lambda: ej.apartado_c(SERIES), Counter({2020: 2, 2023: 1}))
mostrar("d) Porcentaje de series finalizadas por año  (dc = Counter({2020: 2, 2023: 1}))",
        lambda: ej.apartado_d(SERIES, Counter({2020: 2, 2023: 1})), {2020: 40.0, 2023: 20.0})
mostrar("e) Cabecera de serie_mas_temporadas_de_anyo",
        lambda: cabecera(ej.serie_mas_temporadas_de_anyo),
        "def serie_mas_temporadas_de_anyo(series: list[SerieTV], anyo: int) -> tuple[str, int]")
