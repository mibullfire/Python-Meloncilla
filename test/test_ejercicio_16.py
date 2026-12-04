"""Ejercicio 16: imprime lo que calculan tus funciones y el resultado esperado."""
from comun import R3, REPOS, titulo, mostrar
from repos_git import EJEMPLO
import ejercicio_16 as ej

titulo("Ejercicio 16")
mostrar("a) contar_commits_por_mes(EJEMPLO) (diccionario normal)",
        lambda: ej.contar_commits_por_mes(EJEMPLO), {1: 1, 3: 2})
mostrar("a) contar_commits_por_mes(R3)",
        lambda: ej.contar_commits_por_mes(R3), {3: 2, 4: 2})
mostrar("b) contar_commits_por_mes_defaultdict(EJEMPLO)",
        lambda: ej.contar_commits_por_mes_defaultdict(EJEMPLO), {1: 1, 3: 2})
mostrar("c) contar_commits_por_mes_counter(EJEMPLO)",
        lambda: ej.contar_commits_por_mes_counter(EJEMPLO), {1: 1, 3: 2})
mostrar("d) propietario_mas_lenguajes",
        lambda: ej.propietario_mas_lenguajes(REPOS), "ana")
