"""
Ejercicio 2

Implemente las funciones que se especifican a continuación, especificando su cabecera
con typing. (Tipos definidos en patinetes.py)
"""
from collections import defaultdict
from patinetes import AlquilerPatinete, Rango, Coordenadas, EJEMPLO


# a) infracciones_por_usuario, que recibe una lista de tuplas de tipo AlquilerPatinete
#    y devuelve un diccionario en el que las claves son los nombres de usuarios y los
#    valores son conjuntos con las fechas en las que el usuario ha cometido alguna
#    infracción. La función debe implementarse con defaultdict.
# TODO


# b) usuario_mas_infractor, que recibe una lista de tuplas de tipo AlquilerPatinete y
#    devuelve el nombre del usuario que ha cometido más infracciones en días distintos.
# TODO


# c) usuarios_mas_tiempo_total_alquiler, que recibe una lista de tuplas de tipo
#    AlquilerPatinete, un parámetro tarifa (cuyo valor por defecto es None), y un número
#    n (con valor por defecto 3). Devuelve una lista de tuplas (usuario, duración),
#    ordenada de mayor a menor duración, con los nombres de los n usuarios que, teniendo
#    el tipo de tarifa dado como parámetro, han acumulado un mayor tiempo total de
#    alquiler, expresado en segundos. Si tarifa es None, se tendrán en cuenta todos los
#    usuarios independientemente del tipo de tarifa. No se puede usar defaultdict.
#    Defina una función auxiliar para crear el diccionario.
# TODO
