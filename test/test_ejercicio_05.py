"""Ejercicio 5: imprime lo que calculan tus funciones y el resultado esperado."""
from collections import Counter
from datetime import date

from comun import A1, A2, A3, A4, A5, ALQUILERES, titulo, mostrar
import ejercicio_05 as ej

titulo("Ejercicio 5")
mostrar("a) Tipos de pago exclusivos del primer o del último alquiler",
        lambda: ej.apartado_a(ALQUILERES), {"PayPal", "Bizum"})
mostrar("b) Distancia media de los alquileres bonificados",
        lambda: ej.apartado_b(ALQUILERES), 4.25)
mostrar("c) Los 3 alquileres de mayor duración",
        lambda: ej.apartado_c(ALQUILERES), [A4, A2, A1])
mostrar("d) Contador de alquileres por hora de inicio",
        lambda: ej.apartado_d(ALQUILERES), Counter({12: 3, 9: 1, 18: 1}))
mostrar("e) Alquiler de menor consumo de batería por año  (d = {2022: [A1, A2, A3], 2023: [A4, A5]})",
        lambda: ej.apartado_e({2022: [A1, A2, A3], 2023: [A4, A5]}), {2022: A3, 2023: A5})
mostrar("f) (fecha_infracción, días hasta la siguiente) del primer alquiler",
        lambda: ej.apartado_f(ALQUILERES), [(date(2022, 5, 15), 36), (date(2022, 6, 20), 20)])
