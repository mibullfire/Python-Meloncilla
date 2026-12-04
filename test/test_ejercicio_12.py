"""Ejercicio 12: imprime lo que calculan tus funciones y el resultado esperado."""
from comun import REPOS, titulo, mostrar
import ejercicio_12 as ej

titulo("Ejercicio 12")
mostrar("a) contar_repos_por_num_lenguajes (diccionario normal)",
        lambda: ej.contar_repos_por_num_lenguajes(REPOS), {2: 2, 3: 1, 1: 1})
mostrar("b) contar_repos_por_num_lenguajes_defaultdict",
        lambda: ej.contar_repos_por_num_lenguajes_defaultdict(REPOS), {2: 2, 3: 1, 1: 1})
mostrar("c) contar_repos_por_num_lenguajes_counter",
        lambda: ej.contar_repos_por_num_lenguajes_counter(REPOS), {2: 2, 3: 1, 1: 1})
mostrar("d) licencia_mas_commits",
        lambda: ej.licencia_mas_commits(REPOS), "MIT")
