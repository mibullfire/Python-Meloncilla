"""
Definiciones comunes para los ejercicios de alquiler de patinetes (Ejercicios 1, 2, 5 y 6).

Sean las siguientes definiciones de namedtuple, donde:

* nombre: str, es del usuario que alquila el patinete.
* tarifa: str, tipo de tarifa contratada (OCASIONAL, SUSCRIPTOR, ...).
* periodo: Rango de datetime, rango con la fecha y hora en la que se recogió el
  patinete (inicio) y la fecha y hora en la que se soltó (fin).
* coordenadas: Coordenadas, coordenadas en las que se recogió el patinete.
* distancia: float, distancia recorrida en km.
* bateria: Rango de int, rango con el porcentaje de batería al inicio del recorrido
  (inicio) y al final del recorrido (fin).
* bonificado: bool, booleano que indica si el usuario tiene algún tipo de bonificación.
* tipos_pago: set(str), conjunto con los tipos de pago admitidos, por ejemplo,
  "Tarjeta", "Bizum", "Paypal".
* infracciones: list[date], lista ordenada con las fechas de infracciones cometidas
  por el usuario.

El ejemplo de más abajo representa que el usuario Juan Pérez, con tarifa OCASIONAL,
alquiló un patinete el 12 de julio de 2022 desde las 12:30 hasta las 13:00. El patinete
se recogió en el punto con coordenadas (40.730610, -73.935242) y recorrió una distancia
de 4.2 km. Al inicio del alquiler, la batería estaba al 85% y al finalizarlo quedó al 62%.
El alquiler no estaba bonificado y el pago se pudo hacer con Tarjeta o Paypal. El usuario
había cometido previamente dos infracciones: una el 15/5/2022 y otra el 20/6/2022.
"""
from collections import namedtuple
from datetime import date, datetime

Rango = namedtuple("Rango", ["inicio", "fin"])
Coordenadas = namedtuple("Coordenadas", ["lat", "lon"])
AlquilerPatinete = namedtuple("AlquilerPatinete",
    ["nombre", "tarifa", "periodo", "coordenadas", "distancia", "bateria",
     "bonificado", "tipos_pago", "infracciones"])

EJEMPLO = AlquilerPatinete(
    nombre="Juan Pérez",
    tarifa="OCASIONAL",
    periodo=Rango(
        inicio=datetime(2022, 7, 1, 12, 30),
        fin=datetime(2022, 7, 1, 13, 0)
    ),
    coordenadas=Coordenadas(lat=40.730610, lon=-73.935242),
    distancia=4.2,
    bateria=Rango(inicio=85, fin=62),
    bonificado=False,
    tipos_pago={"Tarjeta", "PayPal"},
    infracciones=[date(2022, 5, 15), date(2022, 6, 20)]
)
