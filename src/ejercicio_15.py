"""
Ejercicio 15

Sea `repos` una lista de tuplas de tipo RepoGit (ver repos_git.py), escriba las
expresiones indicadas en los siguientes apartados en una sola línea, utilizando
definiciones por comprensión siempre que sea posible.
"""
from repos_git import RepoGit, EJEMPLO


def apartado_a(repos):
    """
    a) Expresión que devuelva un conjunto con los lenguajes que tiene el primer
    repositorio de la lista repos y no el segundo.
    """
    # TODO
    pass


def apartado_b(repos):
    """
    b) Expresión que devuelva el total de commits realizados en los repositorios que
    usan Java.
    """
    # TODO
    pass


def apartado_c(repos):
    """
    c) Expresión que devuelva una lista de tuplas (propietario, fecha_ultimo_commit) con
    el propietario y la fecha del último commit de los repositorios públicos.
    """
    # TODO
    pass


def apartado_d(repos):
    """
    d) Expresión que devuelva el repositorio que ha usado más lenguajes de programación.
    """
    # TODO
    pass


def apartado_e(d):
    """
    e) Suponga definido un diccionario d de tipo dict[str, list[RepoGit]], cuyas claves
    son lenguajes de programación y los valores son listas con los repositorios que usan
    el lenguaje correspondiente como clave. Escriba una expresión que genere un nuevo
    diccionario en el que las claves sigan siendo los lenguajes de programación, pero los
    valores sean los tres repositorios de cada lista con el commit inicial más reciente.
    """
    # TODO
    pass


def apartado_f(r):
    """
    f) Expresión que, dado un repositorio r de tipo RepoGit, devuelva una lista con los
    días transcurridos entre cada commit consecutivo de ese repositorio. Suponga que r
    tiene al menos dos commits. Recuerde que si f1 y f2 son de tipo datetime, los días
    transcurridos entre ellas se pueden calcular como (f2 - f1).days.
    """
    # TODO
    pass
