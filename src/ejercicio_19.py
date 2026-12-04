"""
Ejercicio 19

Teniendo en cuenta que un ejemplo de tupla de tipo SerieTV es el siguiente (ver EJEMPLO
en series_tv.py), implemente las funciones que se especifican a continuación:

    SerieTV(titulo="Viaje en el Tiempo", episodios=['1x01-El Portal', '1x02-El Experimento',
        '2x01-El Cambio', '2x02-El Dilema Temporal', '2x03-El Confrontamiento Final'],
        generos={"Ciencia Ficción", "Aventura"}, valoracion=4.5,
        fecha_lanzamiento=date(2023, 2, 10), num_temporadas=2, finalizada=False)
"""
from collections import defaultdict
from series_tv import SerieTV, EJEMPLO, parsea_episodio


def episodios_por_temporada(serie: SerieTV) -> dict[int, list[str]]:
    """
    a) episodios_de_temporada, que recibe una tupla de tipo SerieTV y devuelve un
    diccionario (creado con defaultdict) en el que las claves son las temporadas y los
    valores una lista con los episodios de esa temporada. Así, para la serie
    "Viaje en el Tiempo" el resultado de esta función es el diccionario:
    {1: ['1x01-El Portal', '1x02-El Experimento'],
     2: ['2x01-El Cambio', '2x02-El Dilema Temporal', '2x03-El Confrontamiento Final']}.
    Suponga definida una función parsea_episodio que, dada una cadena que representa un
    episodio devuelve una Tuple[int, int, str] con la temporada, el episodio y el título
    del episodio.
    """
    # TODO
    pass


def serie_mas_episodios_por_num_temporadas(series: list[SerieTV]) -> dict[int, SerieTV]:
    """
    b) serie_mas_episodios_por_num_temporadas, que recibe una lista de tuplas de tipo
    SerieTV y devuelve un diccionario (no se puede usar defaultdict) en el que las
    claves son el número total de temporadas y los valores son la serie con el número
    de temporadas dado por la clave con un mayor número de episodios.
    """
    # TODO
    pass


def media_dias_entre_lanzamientos(series: list[SerieTV]) -> int:
    """
    c) media_dias_entre_lanzamientos, que recibe una lista de tuplas de tipo SerieTV y
    devuelve el número medio de días transcurridos entre dos lanzamientos consecutivos
    de series. Por ejemplo, si tenemos tres series cuyas fechas de lanzamiento son el
    20/7/2022, el 5/8/2022 y el 5/10/2022, la función devuelve 38.5, la media entre 16
    y 61, que son los días transcurridos entre el lanzamiento de la primera y la segunda
    serie, y entre el lanzamiento de la segunda y la tercera serie, respectivamente.
    Recuerda que si f1 y f2 son fechas, para saber los días transcurridos entre ambas
    hemos de poner (f2 - f1).days.
    """
    # TODO
    pass
