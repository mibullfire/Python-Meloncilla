"""Ejercicio 6: imprime lo que calculan tus funciones y el resultado esperado."""
from datetime import date

from comun import ALQUILERES, titulo, mostrar
import ejercicio_06 as ej

titulo("Ejercicio 6")
mostrar("a) usuarios_por_fecha_infraccion",
        lambda: dict(ej.usuarios_por_fecha_infraccion(ALQUILERES)),
        {date(2022, 5, 15): {"Ana"}, date(2022, 6, 20): {"Ana", "Luis"},
         date(2022, 7, 10): {"Ana"}, date(2022, 6, 21): {"Luis"},
         date(2022, 6, 22): {"Luis"}, date(2022, 8, 1): {"Luis"}})
mostrar("b) fecha_mas_infracciones",
        lambda: ej.fecha_mas_infracciones(ALQUILERES), date(2022, 6, 20))
mostrar("c) usuarios_mas_tiempo_total_alquiler(alquileres)",
        lambda: ej.usuarios_mas_tiempo_total_alquiler(ALQUILERES),
        [("Eva", 5400), ("Luis", 3900), ("Ana", 3000)])
mostrar("c) usuarios_mas_tiempo_total_alquiler(alquileres, 'OCASIONAL')",
        lambda: ej.usuarios_mas_tiempo_total_alquiler(ALQUILERES, "OCASIONAL"),
        [("Eva", 5400), ("Ana", 1800), ("Luis", 1200)])
mostrar("c) usuarios_mas_tiempo_total_alquiler(alquileres, 'SUSCRIPTOR', 1)",
        lambda: ej.usuarios_mas_tiempo_total_alquiler(ALQUILERES, "SUSCRIPTOR", 1),
        [("Luis", 2700)])
