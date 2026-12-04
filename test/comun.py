"""
Utilidades y datos de prueba comunes para los tests.

Al importarlo añade la carpeta src al path, de modo que los tests pueden
importar los módulos de los ejercicios directamente.
"""
import sys
from collections import Counter
from datetime import date, datetime
from pathlib import Path

SRC = Path(__file__).resolve().parent.parent / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from patinetes import AlquilerPatinete, Rango, Coordenadas  # noqa: E402
from repos_git import RepoGit  # noqa: E402
from series_tv import SerieTV  # noqa: E402


# ----------------------------------------------------------------------------
# Datos de prueba: patinetes
# ----------------------------------------------------------------------------
A1 = AlquilerPatinete("Ana", "OCASIONAL",
                      Rango(datetime(2022, 7, 1, 12, 30), datetime(2022, 7, 1, 13, 0)),
                      Coordenadas(40.73, -73.93), 4.0, Rango(85, 62), False,
                      {"Tarjeta", "PayPal"},
                      [date(2022, 5, 15), date(2022, 6, 20), date(2022, 7, 10)])
A2 = AlquilerPatinete("Luis", "SUSCRIPTOR",
                      Rango(datetime(2022, 7, 2, 9, 0), datetime(2022, 7, 2, 9, 45)),
                      Coordenadas(37.38, -5.98), 6.5, Rango(90, 40), True,
                      {"Bizum"},
                      [date(2022, 6, 20)])
A3 = AlquilerPatinete("Ana", "SUSCRIPTOR",
                      Rango(datetime(2022, 8, 3, 12, 10), datetime(2022, 8, 3, 12, 30)),
                      Coordenadas(37.39, -5.99), 2.0, Rango(70, 60), True,
                      {"Tarjeta"},
                      [date(2022, 6, 20), date(2022, 7, 10)])
A4 = AlquilerPatinete("Eva", "OCASIONAL",
                      Rango(datetime(2022, 8, 4, 18, 0), datetime(2022, 8, 4, 19, 30)),
                      Coordenadas(36.72, -4.42), 12.0, Rango(100, 30), False,
                      {"PayPal", "Bizum"},
                      [])
A5 = AlquilerPatinete("Luis", "OCASIONAL",
                      Rango(datetime(2022, 8, 5, 12, 45), datetime(2022, 8, 5, 13, 5)),
                      Coordenadas(37.40, -6.00), 3.5, Rango(60, 55), False,
                      {"Tarjeta", "Bizum"},
                      [date(2022, 6, 21), date(2022, 6, 22), date(2022, 8, 1)])
ALQUILERES = [A1, A2, A3, A4, A5]


# ----------------------------------------------------------------------------
# Datos de prueba: repositorios Git
# ----------------------------------------------------------------------------
R1 = RepoGit("alpha", "ana", {"Python", "Java"}, False, 4.0,
             [datetime(2023, 1, 1, 10, 0), datetime(2023, 1, 1, 10, 30),
              datetime(2023, 1, 3, 10, 30)], "MIT")
R2 = RepoGit("beta", "luis", {"Java", "C"}, True, 3.0,
             [datetime(2023, 2, 1, 9, 0), datetime(2023, 2, 1, 12, 0)], "GPLv3")
R3 = RepoGit("gamma", "ana", {"Python", "R", "C"}, True, 5.0,
             [datetime(2023, 3, 5, 8, 0), datetime(2023, 3, 10, 8, 0),
              datetime(2023, 4, 1, 8, 0), datetime(2023, 4, 2, 9, 0)], "MIT")
R4 = RepoGit("delta", "eva", {"Java"}, False, 2.0,
             [datetime(2023, 5, 20, 10, 0)], "Propietaria")
REPOS = [R1, R2, R3, R4]


# ----------------------------------------------------------------------------
# Datos de prueba: series de TV
# ----------------------------------------------------------------------------
S1 = SerieTV("Viaje en el Tiempo",
             ['1x01-El Portal', '1x02-El Experimento', '2x01-El Cambio',
              '2x02-El Dilema Temporal', '2x03-El Confrontamiento Final'],
             {"Ciencia Ficción", "Aventura"}, 4.5, date(2023, 2, 10), 2, False)
S2 = SerieTV("La Casa", ['1x01-Piloto', '1x02-La Llave', '1x03-El Robo'],
             {"Drama", "Thriller"}, 4.0, date(2020, 7, 20), 1, True)
S3 = SerieTV("Médicos", ['1x01-Urgencias', '2x01-Guardia', '3x01-Alta', '3x02-Final'],
             {"Drama"}, 3.5, date(2020, 8, 5), 3, True)
S4 = SerieTV("Risas", ['1x01-Chiste'],
             {"Comedia", "Drama"}, 3.0, date(2021, 10, 5), 1, False)
S5 = SerieTV("Sombras", ['1x01-A', '1x02-B', '2x01-C', '2x02-D', '2x03-E', '2x04-F'],
             {"Drama", "Misterio"}, 4.8, date(2023, 6, 1), 2, True)
SERIES = [S1, S2, S3, S4, S5]


def serie_con_fecha(titulo: str, fecha: date) -> SerieTV:
    """Crea una serie mínima con la fecha de lanzamiento dada."""
    return SerieTV(titulo, ['1x01-X'], {"Drama"}, 3.0, fecha, 1, False)


# ----------------------------------------------------------------------------
# Utilidades
# ----------------------------------------------------------------------------
def titulo(texto: str):
    print("=" * 70)
    print(texto)
    print("=" * 70)


def mostrar(apartado: str, calculado, esperado):
    """
    Imprime lo que has calculado y el resultado esperado.
    `calculado` es una función sin argumentos (lambda) para que, si tu código
    lanza una excepción, se muestre y se siga con el siguiente apartado.
    """
    try:
        valor = calculado()
    except Exception as e:
        valor = f"<excepción {type(e).__name__}: {e}>"
    print()
    print(apartado)
    print(f"   Calculado: {abreviar(valor)}")
    print(f"   Esperado:  {abreviar(esperado)}")


class _Corto:
    """Objeto cuyo repr es un texto corto (para mostrar tuplas largas abreviadas)."""
    def __init__(self, texto):
        self.texto = texto

    def __repr__(self):
        return self.texto


def abreviar(valor):
    """Sustituye alquileres, repositorios y series por una versión corta para imprimirlos."""
    if isinstance(valor, AlquilerPatinete):
        return _Corto(f"Alquiler({valor.nombre}, {valor.periodo.inicio:%d/%m/%Y %H:%M})")
    if isinstance(valor, RepoGit):
        return _Corto(f"Repo({valor.nombre})")
    if isinstance(valor, SerieTV):
        return _Corto(f"Serie({valor.titulo})")
    if isinstance(valor, list):
        return [abreviar(v) for v in valor]
    if isinstance(valor, tuple) and not hasattr(valor, "_fields"):
        return tuple(abreviar(v) for v in valor)
    if isinstance(valor, dict) and not isinstance(valor, Counter):
        return {k: abreviar(v) for k, v in valor.items()}
    return valor


def lo_que_muestra(expresion: str, contexto: dict) -> str:
    """Devuelve lo que mostraría print(expresion), o ERROR si lanza una excepción."""
    try:
        return str(eval(expresion, dict(contexto)))
    except Exception:
        return "ERROR"


def valor_de(expresion: str, contexto: dict):
    """Devuelve el valor de la expresión, o "ERROR" si lanza una excepción."""
    try:
        return eval(expresion, dict(contexto))
    except Exception:
        return "ERROR"


def cabecera(f) -> str:
    """Devuelve la cabecera de una función como texto (nombre, parámetros y tipos)."""
    import inspect
    return f"def {f.__name__}{inspect.signature(f)}"
