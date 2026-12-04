"""
Ejercicio 1

Sea `alquileres` una lista de tuplas de tipo AlquilerPatinete (ver patinetes.py),
escriba una sola sentencia utilizando definiciones por comprensión, siempre que sea
posible, para resolver los siguientes apartados.
"""
from collections import Counter
from patinetes import AlquilerPatinete, Rango, Coordenadas, EJEMPLO


def apartado_a(alquileres):
    """
    a) Obtener un conjunto con los tipos de pago que se usan tanto en el primer alquiler
    como en el último alquiler de la lista. Suponga que hay al menos 2 alquileres.
    """
    # TODO
    pass


def apartado_b(alquileres):
    """
    b) Calcular la distancia total que se ha recorrido en todos los alquileres no bonificados.
    """
    # TODO
    pass


def apartado_c(alquileres):
    """
    c) Obtener una lista con los 3 alquileres con un mayor consumo de batería, ordenados
    de mayor a menor consumo.
    """
    # TODO
    pass


def apartado_d(alquileres):
    """
    d) Obtener un diccionario contador (Counter) que contabilice cuantos alquileres
    comienzan en cada hora del día.
    """
    # TODO
    pass


def apartado_e(d):
    """
    e) Suponiendo definido un diccionario d de tipo dict[int, list[AlquilerPatinete]],
    en el que cada clave es un entero que representa un mes y cada valor es la lista de
    alquileres realizados ese mes, obtener un nuevo diccionario cuyas claves sean los
    meses y cuyos valores sean el alquiler de mayor duración correspondiente a cada mes.
    """
    # TODO
    pass


def apartado_f(alquileres):
    """
    f) Devolver la media de días transcurridos entre las infracciones registradas en el
    primer alquiler de la lista. Suponga que el alquiler tiene al menos dos infracciones.
    """
    # TODO
    pass
