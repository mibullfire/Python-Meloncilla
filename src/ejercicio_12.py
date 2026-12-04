"""
Ejercicio 12

Teniendo en cuenta que un ejemplo de tupla de tipo RepoGit es el siguiente (ver
EJEMPLO en repos_git.py), implemente las funciones que se especifican a continuación,
especificando su cabecera con typing.

    RepoGit(nombre="DataScience101", propietario="data_ninja", lenguajes={"Python", "R"},
            privado=False, puntuacion=4.7,
            commits=[datetime(2023, 1, 15, 10, 0), datetime(2023, 3, 20, 14, 30),
                     datetime(2023, 3, 25, 11, 45)],
            licencia="MIT")
"""
from collections import Counter, defaultdict
from repos_git import RepoGit, EJEMPLO


# a) contar_repos_por_num_lenguajes, que recibe una lista de repositorios de tipo
#    RepoGit y devuelve un diccionario en el que las claves son números enteros que
#    representan los números de lenguajes de los repositorios, y los valores el número
#    de repositorios que tienen ese número de lenguajes. Por ejemplo, si la función
#    devuelve un diccionario {3: 19, 2: 9} habrá 19 repositorios que usan 3 lenguajes
#    y 9 que usan 2. Implemente esta función usando un diccionario "normal".
# TODO


# b) Implementa la misma función del apartado a) pero usando defaultdict.
#    (Llámala contar_repos_por_num_lenguajes_defaultdict)
# TODO


# c) Implementa la misma función del apartado a) pero usando Counter.
#    (Llámala contar_repos_por_num_lenguajes_counter)
# TODO


# d) licencia_mas_commits, que recibe una lista de tuplas de tipo RepoGit y devuelve
#    la licencia en la que se han realizado más commits.
# TODO
