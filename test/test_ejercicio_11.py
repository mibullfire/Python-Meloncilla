"""Ejercicio 11: imprime lo que calculan tus funciones y el resultado esperado."""
from datetime import datetime

from comun import R1, R2, R3, R4, REPOS, RepoGit, titulo, mostrar
import ejercicio_11 as ej

titulo("Ejercicio 11")
mostrar("a) Lenguajes comunes al primer y segundo repositorio",
        lambda: ej.apartado_a(REPOS), {"Java"})
mostrar("b) Puntuación media de los repositorios que usan Java",
        lambda: ej.apartado_b(REPOS), 3.0)
mostrar("c) (nombre, num_commits) de los repositorios privados",
        lambda: ej.apartado_c(REPOS), [("beta", 2), ("gamma", 4)])
mostrar("d) Repositorio con el último commit más reciente",
        lambda: ej.apartado_d(REPOS), R4)
mostrar("e) Los 3 repositorios con más commits por lenguaje  (d = {'Java': [R4, R1, R2, R3], 'Python': [R1, R3]})",
        lambda: ej.apartado_e({"Java": [R4, R1, R2, R3], "Python": [R1, R3]}),
        {"Java": [R3, R1, R2], "Python": [R3, R1]})
r = RepoGit("x", "y", {"Python"}, False, 1.0,
            [datetime(2023, 1, 1, 9, 0), datetime(2023, 1, 1, 9, 10), datetime(2023, 1, 1, 11, 10)], "MIT")
mostrar("f) Segundos entre commits consecutivos  (commits a las 9:00, 9:10 y 11:10)",
        lambda: ej.apartado_f(r), [600, 7200])
