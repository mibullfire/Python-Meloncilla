"""Ejercicio 2: imprime lo que calculan tus funciones y el resultado esperado."""
from datetime import date

from comun import ALQUILERES, titulo, mostrar
import ejercicio_02 as ej

titulo("Ejercicio 2")
mostrar("a) infracciones_por_usuario",
        lambda: dict(ej.infracciones_por_usuario(ALQUILERES)),
        {"Ana": {date(2022, 5, 15), date(2022, 6, 20), date(2022, 7, 10)},
         "Luis": {date(2022, 6, 20), date(2022, 6, 21), date(2022, 6, 22), date(2022, 8, 1)}})
mostrar("b) usuario_mas_infractor",
        lambda: ej.usuario_mas_infractor(ALQUILERES), "Luis")
mostrar("c) usuarios_mas_tiempo_total_alquiler(alquileres)",
        lambda: ej.usuarios_mas_tiempo_total_alquiler(ALQUILERES),
        [("Eva", 5400), ("Luis", 3900), ("Ana", 3000)])
mostrar("c) usuarios_mas_tiempo_total_alquiler(alquileres, 'OCASIONAL')",
        lambda: ej.usuarios_mas_tiempo_total_alquiler(ALQUILERES, "OCASIONAL"),
        [("Eva", 5400), ("Ana", 1800), ("Luis", 1200)])
mostrar("c) usuarios_mas_tiempo_total_alquiler(alquileres, 'SUSCRIPTOR', 1)",
        lambda: ej.usuarios_mas_tiempo_total_alquiler(ALQUILERES, "SUSCRIPTOR", 1),
        [("Luis", 2700)])
