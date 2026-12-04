"""
Definiciones comunes para los ejercicios de series de TV (Ejercicios 18, 19, 21 y 22).

Sea la tupla con nombre SerieTV, donde:

* titulo es el título de la serie.
* episodios es la lista de episodios de la serie. Cada episodio es una cadena que tiene
  el formato TxE-titulo, donde T es el número de la temporada y E el del episodio.
  Por ejemplo, "1x01-El Inicio" sería el título del primer episodio de la primera temporada.
* generos son los géneros a los que pertenece la serie.
* valoracion es la valoración que dan los usuarios a la serie.
* fecha_lanzamiento es la fecha en la que se estrenó el primer capítulo de la serie.
* num_temporadas es el número de temporadas de la serie.
* finalizada indica si la serie ha finalizado (True) o sigue en emisión (False).
"""
from datetime import date
from typing import NamedTuple, Tuple

SerieTV = NamedTuple('SerieTV', [('titulo', str), ('episodios', list[str]),
    ('generos', set[str]), ('valoracion', float), ('fecha_lanzamiento', date),
    ('num_temporadas', int), ('finalizada', bool)])

EJEMPLO = SerieTV(titulo="Viaje en el Tiempo", episodios=['1x01-El Portal', '1x02-El Experimento',
    '2x01-El Cambio', '2x02-El Dilema Temporal', '2x03-El Confrontamiento Final'],
    generos={"Ciencia Ficción", "Aventura"}, valoracion=4.5,
    fecha_lanzamiento=date(2023, 2, 10), num_temporadas=2, finalizada=False)


def parsea_episodio(episodio: str) -> Tuple[int, int, str]:
    """
    En los enunciados se supone definida. Dada una cadena que representa un episodio
    (formato "TxE-titulo") devuelve una tupla con la temporada, el episodio y el título.
    """
    # TODO
    pass
