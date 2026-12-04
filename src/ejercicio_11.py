"""
Ejercicio 11

Sea `repos` una lista de tuplas de tipo RepoGit (ver repos_git.py), escriba las
expresiones indicadas en los siguientes apartados en una sola línea, utilizando
definiciones por comprensión siempre que sea posible.
"""
from repos_git import RepoGit, EJEMPLO


def apartado_a(repos):
    """
    a) Expresión que devuelva un conjunto con los lenguajes comunes al primer y segundo
    repositorio de la lista repos.
    """
    # TODO
    pass


def apartado_b(repos):
    """
    b) Expresión que devuelva la puntuación media de los repositorios que usan Java.
    """
    # TODO
    pass


def apartado_c(repos):
    """
    c) Expresión que devuelva una lista de tuplas (nombre, num_commits) con el nombre y
    el número de commits de los repositorios privados.
    """
    # TODO
    pass


def apartado_d(repos):
    """
    d) Expresión que devuelva el repositorio cuyo último commit sea el más reciente.
    Suponga que todos los repositorios tienen al menos un commit.
    """
    # TODO
    pass


def apartado_e(d):
    """
    e) Suponga definido un diccionario d de tipo dict[str, list[RepoGit]], cuyas claves
    son lenguajes de programación y los valores son listas con los repositorios que usan
    el lenguaje correspondiente como clave. Escriba una expresión que devuelva otro
    diccionario a partir de d en el que las claves sigan siendo los lenguajes de
    programación, pero los valores sean una lista con los 3 repositorios con más commits
    para cada lenguaje.
    """
    # TODO
    pass


def apartado_f(r):
    """
    f) Expresión que, dado un repositorio r de tipo RepoGit, devuelva una lista con los
    segundos transcurridos entre cada commit consecutivo. Suponga que r tiene al menos
    dos commits. Recuerde que si f1 y f2 son de tipo datetime, los segundos transcurridos
    entre ellas se pueden calcular como (f2 - f1).seconds.
    """
    # TODO
    pass
