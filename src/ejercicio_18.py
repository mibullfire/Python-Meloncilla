"""
Ejercicio 18

Sea `series` una lista de tuplas de tipo SerieTV (ver series_tv.py), escriba una sola
sentencia utilizando definiciones por comprensión, siempre que sea posible, para
resolver los siguientes apartados.
"""
from collections import Counter
from series_tv import SerieTV, EJEMPLO


def apartado_a(series):
    """
    a) Calcular la suma de las valoraciones de las series que tengan "Drama" entre sus
    géneros.
    """
    # TODO
    pass


def apartado_b(series):
    """
    b) Obtener una lista con las 3 series con más episodios.
    """
    # TODO
    pass


def apartado_c(series):
    """
    c) Almacenar en una variable dc un diccionario contador (Counter) cuyas claves sean
    los años de estreno y los valores el número total de series finalizadas que se
    lanzaron en el año al que hace referencia la clave.
    """
    # TODO
    dc = None
    return dc


def apartado_d(series, dc):
    """
    d) Suponiendo definido el diccionario dc del apartado anterior, obtener un nuevo
    diccionario a partir de dc, en el que las claves sean los años, y los valores el
    porcentaje de series finalizadas en el año dado por la clave con respecto al número
    total de series.
    """
    # TODO
    pass


# e) Escribe usando la librería typing la cabecera de una función llamada
#    serie_mas_temporadas_de_anyo, que tome una lista de tuplas de tipo SerieTV y un año
#    y devuelva una tupla con el título y el número de temporadas de la serie del año
#    dado como parámetro que tiene más temporadas.
# TODO
