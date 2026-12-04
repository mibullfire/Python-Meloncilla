"""
Ejercicio 22

Implemente las funciones que se especifican a continuación. (Tipos definidos en
series_tv.py)
"""
from collections import defaultdict
from series_tv import SerieTV, EJEMPLO, parsea_episodio


def total_episodios_por_anyo(series: list[SerieTV]) -> dict[int, int]:
    """
    a) total_episodios_por_anyo, que recibe una lista de tuplas de tipo SerieTV y
    devuelve un diccionario (creado con defaultdict) en el que las claves son los años
    de lanzamiento y los valores el total de episodios de las series lanzadas ese año.
    """
    # TODO
    pass


def episodio_titulo_mas_largo_por_temporada(serie: SerieTV) -> dict[int, str]:
    """
    b) episodio_titulo_mas_largo_por_temporada, que recibe una tupla de tipo SerieTV y
    devuelve un diccionario (no se puede usar defaultdict) en el que las claves son
    enteros que representan las temporadas y los valores los títulos de los capítulos
    con más caracteres de cada temporada. Así, para la serie "Viaje en el Tiempo" el
    resultado de esta función es el diccionario:
    {1: 'El Experimento', 2: 'El Confrontamiento Final'}.
    Suponga definida una función parsea_episodio que, dada una cadena que representa un
    episodio devuelve una Tuple[int, int, str] con la temporada, el episodio y el título
    del episodio.
    """
    # TODO
    pass


def menor_periodo_entre_lanzamientos(series: list[SerieTV]) -> int:
    """
    c) menor_periodo_entre_lanzamientos, que recibe una lista de tuplas de tipo SerieTV
    y devuelve el menor número de días transcurridos entre dos lanzamientos consecutivos
    de series. Por ejemplo, si tenemos tres series cuyas fechas de lanzamiento son el
    20/7/2022, el 5/8/2022 y el 5/10/2022, la función devuelve 16, el periodo menor
    entre lanzamientos, teniendo en cuenta que 16 y 61, son los días transcurridos entre
    el lanzamiento de la primera y la segunda serie, y entre el lanzamiento de la
    segunda y la tercera serie, respectivamente. Recuerda que si f1 y f2 son fechas,
    para saber los días transcurridos entre ambas hemos de poner (f2 - f1).days.
    """
    # TODO
    pass
