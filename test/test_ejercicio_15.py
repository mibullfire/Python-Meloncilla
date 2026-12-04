"""Ejercicio 15: imprime lo que calculan tus funciones y el resultado esperado."""
from datetime import datetime

from comun import R1, R2, R3, R4, REPOS, titulo, mostrar
import ejercicio_15 as ej

titulo("Ejercicio 15")
mostrar("a) Lenguajes del primer repositorio que no tiene el segundo",
        lambda: ej.apartado_a(REPOS), {"Python"})
mostrar("b) Total de commits de los repositorios que usan Java",
        lambda: ej.apartado_b(REPOS), 6)
mostrar("c) (propietario, fecha_ultimo_commit) de los repositorios públicos",
        lambda: ej.apartado_c(REPOS),
        [("ana", datetime(2023, 1, 3, 10, 30)), ("eva", datetime(2023, 5, 20, 10, 0))])
mostrar("d) Repositorio con más lenguajes",
        lambda: ej.apartado_d(REPOS), R3)
mostrar("e) Los 3 repositorios con el commit inicial más reciente  (d = {'Java': [R1, R4, R2, R3], 'Python': [R1, R3]})",
        lambda: ej.apartado_e({"Java": [R1, R4, R2, R3], "Python": [R1, R3]}),
        {"Java": [R4, R3, R2], "Python": [R3, R1]})
mostrar("f) Días entre commits consecutivos de R3",
        lambda: ej.apartado_f(R3), [5, 22, 1])
