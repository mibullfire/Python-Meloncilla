"""Ejercicio 1: imprime lo que calculan tus funciones y el resultado esperado."""
from collections import Counter
from datetime import date

from comun import A1, A2, A3, A4, A5, ALQUILERES, titulo, mostrar
import ejercicio_01 as ej

titulo("Ejercicio 1")
mostrar("a) Tipos de pago comunes al primer y último alquiler",
        lambda: ej.apartado_a(ALQUILERES), {"Tarjeta"})
mostrar("b) Distancia total de los alquileres no bonificados",
        lambda: ej.apartado_b(ALQUILERES), 19.5)
mostrar("c) Los 3 alquileres con mayor consumo de batería",
        lambda: ej.apartado_c(ALQUILERES), [A4, A2, A1])
mostrar("d) Contador de alquileres por hora de inicio",
        lambda: ej.apartado_d(ALQUILERES), Counter({12: 3, 9: 1, 18: 1}))
mostrar("e) Alquiler de mayor duración por mes  (d = {7: [A1, A2], 8: [A3, A4, A5]})",
        lambda: ej.apartado_e({7: [A1, A2], 8: [A3, A4, A5]}), {7: A2, 8: A4})
mostrar("f) Media de días entre infracciones del primer alquiler",
        lambda: ej.apartado_f(ALQUILERES), 28.0)
