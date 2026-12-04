"""
Ejercicio 5

Sea `alquileres` una lista de tuplas de tipo AlquilerPatinete (ver patinetes.py),
escriba una sola sentencia utilizando definiciones por comprensión, siempre que sea
posible, para resolver los siguientes apartados.
"""
from collections import Counter
from patinetes import AlquilerPatinete, Rango, Coordenadas, EJEMPLO


def apartado_a(alquileres):
    """
    a) Obtener un conjunto con los tipos de pago que aparecen exclusivamente en uno de
    los dos alquileres (el primero o el último), pero no en ambos. Se supone que la lista
    contiene al menos dos alquileres.
    """
    # TODO
    pass


def apartado_b(alquileres):
    """
    b) Calcular la distancia media que se ha recorrido en todos los alquileres bonificados.
    """
    # TODO
    pass


def apartado_c(alquileres):
    """
    c) Obtener una lista con los 3 alquileres con una mayor duración, ordenados de mayor
    a menor duración.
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
    en el que cada clave es un entero que representa un año y cada valor es la lista de
    alquileres realizados ese año, obtener un nuevo diccionario cuyas claves sean los
    años y cuyos valores sean el alquiler de menor consumo de batería correspondiente
    a cada año.
    """
    # TODO
    pass


def apartado_f(alquileres):
    """
    f) Devolver una lista de tuplas (fecha_infracción, días), donde cada tupla contiene
    la fecha de la infracción y el número de días transcurridos hasta la siguiente
    infracción, correspondiente al primer alquiler de la lista. Suponga que el alquiler
    tiene al menos dos infracciones.
    """
    # TODO
    pass
