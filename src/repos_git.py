"""
Definiciones comunes para los ejercicios de repositorios Git (Ejercicios 11, 12, 15 y 16).

Sea la siguiente definición de la namedtuple RepoGit que representa un repositorio Git,
donde:

* nombre, es nombre del repositorio.
* propietario, es el nombre del usuario propietario del repositorio.
* lenguajes, es un conjunto con los lenguajes de programación usados en el repositorio.
* privado, que indica si el repositorio es privado (True) o público (False).
* puntuacion, es la puntuación que dan los usuarios al repositorio.
* commits, lista ordenada por fecha y hora con la fecha y hora de los commits
  realizados en el repositorio.
* licencia, licencia del código del repositorio, por ejemplo, MIT, GPLv3 o Propietaria.
"""
from datetime import datetime
from typing import NamedTuple

RepoGit = NamedTuple("RepoGit",
    [("nombre", str), ("propietario", str), ("lenguajes", set[str]),
     ("privado", bool), ("puntuacion", float), ("commits", list[datetime]),
     ("licencia", str)])

EJEMPLO = RepoGit(nombre="DataScience101", propietario="data_ninja", lenguajes={"Python", "R"},
                  privado=False, puntuacion=4.7,
                  commits=[datetime(2023, 1, 15, 10, 0), datetime(2023, 3, 20, 14, 30),
                           datetime(2023, 3, 25, 11, 45)],
                  licencia="MIT")
