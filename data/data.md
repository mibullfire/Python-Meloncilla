# Ejemplo de ejercicios

## Ejercicio 1

Sean las siguientes definiciones de `namedtuple`:

```python
Rango = namedtuple("Rango", ["inicio", "fin"])
Coordenadas = namedtuple("Coordenadas", ["lat", "lon"])
AlquilerPatinete = namedtuple("AlquilerPatinete",
    ["nombre", "tarifa", "periodo", "coordenadas", "distancia", "bateria",
     "bonificado", "tipos_pago", "infracciones"])
```

donde:

* `nombre`: `str`, es del usuario que alquila el patinete.
* `tarifa`: `str`, tipo de tarifa contratada (`OCASIONAL`, `SUSCRIPTOR`, ...).
* `periodo`: `Rango` de `datetime`, rango con la fecha y hora en la que se recogió el patinete (`inicio`) y la fecha y hora en la que se soltó (`fin`).
* `coordenadas`: `Coordenadas`, coordenadas en las que se recogió el patinete.
* `distancia`: `float`, distancia recorrida en km.
* `bateria`: `Rango` de `int`, rango con el porcentaje de batería al inicio del recorrido (`inicio`) y al final del recorrido (`fin`).
* `bonificado`: `bool`, booleano que indica si el usuario tiene algún tipo de bonificación.
* `tipos_pago`: `set(str)`, conjunto con los tipos de pago admitidos, por ejemplo, `"Tarjeta"`, `"Bizum"`, `"Paypal"`.
* `infracciones`: `list[date]`, lista ordenada con las fechas de infracciones cometidas por el usuario.

Un ejemplo concreto de una tupla de este tipo es el que se muestra más abajo que representa que el usuario Juan Pérez, con tarifa OCASIONAL, alquiló un patinete el 12 de julio de 2022 desde las 12:30 hasta las 13:00. El patinete se recogió en el punto con coordenadas (40.730610, -73.935242) y recorrió una distancia de 4.2 km. Al inicio del alquiler, la batería estaba al 85% y al finalizarlo quedó al 62%. El alquiler no estaba bonificado y el pago se pudo hacer con Tarjeta o Paypal. El usuario había cometido previamente dos infracciones: una el 15/5/2022 y otra el 20/6/2022.

```python
AlquilerPatinete(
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
```

Sea `alquileres` una lista de tuplas de tipo `AlquilerPatinete`, escriba una sola sentencia utilizando definiciones por comprensión, siempre que sea posible, para resolver los siguientes apartados:

* **a)** Obtener un conjunto con los tipos de pago que se usan tanto en el primer alquiler como en el último alquiler de la lista. Suponga que hay al menos 2 alquileres.
* **b)** Calcular la distancia total que se ha recorrido en todos los alquileres no bonificados.
* **c)** Obtener una lista con los 3 alquileres con un mayor consumo de batería, ordenados de mayor a menor consumo.
* **d)** Obtener un diccionario contador (`Counter`) que contabilice cuantos alquileres comienzan en cada hora del día.
* **e)** Suponiendo definido un diccionario `d` de tipo `dict[int, list[AlquilerPatinete]]`, en el que cada clave es un entero que representa un mes y cada valor es la lista de alquileres realizados ese mes, obtener un nuevo diccionario cuyas claves sean los meses y cuyos valores sean el alquiler de mayor duración correspondiente a cada mes.
* **f)** Devolver la media de días transcurridos entre las infracciones registradas en el primer alquiler de la lista. Suponga que el alquiler tiene al menos dos infracciones.

---

### Ejercicio 2

Implemente las funciones que se especifican a continuación, especificando su cabecera con `typing`.

* **a)** `infracciones_por_usuario`, que recibe una lista de tuplas de tipo `AlquilerPatinete` y devuelve un diccionario en el que las claves son los nombres de usuarios y los valores son conjuntos con las fechas en las que el usuario ha cometido alguna infracción. La función debe implementarse con `defaultdict`.
* **b)** `usuario_mas_infractor`, que recibe una lista de tuplas de tipo `AlquilerPatinete` y devuelve el nombre del usuario que ha cometido más infracciones en días distintos.
* **c)** `usuarios_mas_tiempo_total_alquiler`, que recibe una lista de tuplas de tipo `AlquilerPatinente`, un parámetro `tarifa` (cuyo valor por defecto es `None`), y un número `n` (con valor por defecto `3`). Devuelve una lista de tuplas `(usuario, duración)`, ordenada de mayor a menor duración, con los nombres de los `n` usuarios que, teniendo el tipo de tarifa dado como parámetro, han acumulado un mayor tiempo total de alquiler, expresado en segundos. Si `tarifa` es `None`, se tendrán en cuenta todos los usuarios independientemente del tipo de tarifa. No se puede usar `defaultdict`. Defina una función auxiliar para crear el diccionario.

---

### Ejercicio 3

Dadas las siguientes funciones indique qué muestra por consola la sentencia `print` especificada más abajo:

```python
def f1(s1, s2):
    c = Counter(s1 & s2)
    c.update(s1 - s2)
    c.update([1])
    return c

def f2(lst, fa, fb):
    d = {}
    for e in lst:
        if fa(e):
            d[e] = fb(e)
    return d

def f3(d1, d2):
    r = []
    for k1, k2 in zip(sorted(d1), sorted(d2)):
        r.append((k1, d2[k2]))
    return r
```

* **a)** `print(f1({1, 2, 3}, {2, 3, 4}))`
* **b)** `print(f2(range(1, 6), fa=lambda x: x % 2 == 0, fb=lambda x: x * 3))`
* **c)** `print(f3({3: 'a', 1: 'b'}, {2: 'x', 4: 'y'}))`

---

### Ejercicio 4

Dado el siguiente diccionario, escribe el valor que devuelven las siguientes expresiones, o `ERROR` si la expresión es incorrecta.

```python
d = {"rojo": [(3, 1)], "verde": [(2, 2), (1, 3)], "azul": [(0, 4), (1, 3)]}
```

* **a)** `d["rojo"][0][1]`
* **b)** `min(d["azul"])`
* **c)** `sum(b for _, b in d.items())`
* **d)** `sorted((k, v[0]) for k, v in d.items() if len(v) > 1)`

---

### Ejercicio 5

Sea `alquileres` una lista de tuplas de tipo `AlquilerPatinete` (definida anteriormente), escriba una sola sentencia utilizando definiciones por comprensión, siempre que sea posible, para resolver los siguientes apartados:

* **a)** Obtener un conjunto con los tipos de pago que aparecen exclusivamente en uno de los dos alquileres (el primero o el último), pero no en ambos. Se supone que la lista contiene al menos dos alquileres.
* **b)** Calcular la distancia media que se ha recorrido en todos los alquileres bonificados.
* **c)** Obtener una lista con los 3 alquileres con una mayor duración, ordenados de mayor a menor duración.
* **d)** Obtener un diccionario contador (`Counter`) que contabilice cuantos alquileres comienzan en cada hora del día.
* **e)** Suponiendo definido un diccionario `d` de tipo `dict[int, list[AlquilerPatinete]]`, en el que cada clave es un entero que representa un año y cada valor es la lista de alquileres realizados ese año, obtener un nuevo diccionario cuyas claves sean los años y cuyos valores sean el alquiler de menor consumo de batería correspondiente a cada año.
* **f)** Devolver una lista de tuplas `(fecha_infracción, días)`, donde cada tupla contiene la fecha de la infracción y el número de días transcurridos hasta la siguiente infracción, correspondiente al primer alquiler de la lista. Suponga que el alquiler tiene al menos dos infracciones.

---

### Ejercicio 6

Implemente las funciones que se especifican a continuación, especificando su cabecera con `typing`.

* **a)** `usuarios_por_fecha_infraccion`, que recibe una lista de tuplas de tipo `AlquilerPatinete` y devuelve un diccionario en el que las claves son las fechas de las infracciones y los valores son conjuntos con los nombres de los usuarios que hayan cometido una infracción en esa fecha. La función debe implementarse con `defaultdict`.
* **b)** `fecha_mas_infracciones`, que recibe una lista de tuplas de tipo `AlquilerPatinete` y devuelve la fecha en la que más usuarios distintos han cometido una infracción.
* **c)** `usuarios_mas_tiempo_total_alquiler`, que recibe una lista de tuplas de tipo `AlquilerPatinente`, un parámetro `tarifa` (cuyo valor por defecto es `None`), y un número `n` (con valor por defecto `3`). Devuelve una lista de tuplas `(usuario, duración)`, ordenada de mayor a menor duración, con los nombres de los `n` usuarios que, teniendo el tipo de tarifa dado como parámetro, han acumulado un mayor tiempo total de alquiler, expresado en segundos. Si `tarifa` es `None`, se tendrán en cuenta todos los usuarios independientemente del tipo de tarifa. No se puede usar `defaultdict`. Defina una función auxiliar para crear el diccionario.

---

### Ejercicio 7

Dadas las siguientes funciones indique qué muestra por consola la sentencia `print` especificada más abajo:

```python
def f1(s1, s2):
    c = Counter(s1 - s2)
    c.update(s1 & s2)
    c.update([2])
    return c

def f2(lst, fa, fb):
    d = {}
    for e in lst:
        if fa(e):
            d[e] = fb(e)
    return d

def f3(d1, d2):
    r = []
    for k1, k2 in zip(sorted(d1), sorted(d2)):
        r.append((k1, d2[k2]))
    return r
```

* **a)** `print(f1({1, 2, 3}, {2, 3, 4}))`
* **b)** `print(f2(range(1, 6), fa=lambda x: x % 2 != 0, fb=lambda x: x ** 2))`
* **c)** `print(f3({3: 'a', 1: 'b'}, {2: 'x', 4: 'y'}))`

---

### Ejercicio 8

Dado el siguiente diccionario, escribe el valor que devuelven las siguientes expresiones, o `ERROR` si la expresión es incorrecta.

```python
d = {"ana": [(1, 2), (3, 4)], "luis": [(0, 5)], "eva": [(2, 1), (1, 1)]}
```

* **a)** `d["ana"][0][1]`
* **b)** `max(d["eva"])`
* **c)** `sum(b for _, b in d.items())`
* **d)** `sorted((k, v[0]) for k, v in d.items() if len(v) > 1)`

---

### Ejercicio 9

Dadas las siguientes funciones indique qué muestra por consola la sentencia `print` especificada más abajo:

```python
def f1(it1, it2):
    r = []
    it1, it2 = sorted(it1), sorted(it2)
    for t in zip(it1, it2):
        r.append(t[1])
    return r[:2]

def f2(x, y=2006, z=2005):
    d = dict(enumerate(range(x, y)))
    c = Counter()
    c.update(d)
    c.update([y, z])
    return c

def f3(s1, s2):
    res = set()
    if len(s1) > len(s2):
        res = s1 - s2
    else:
        res = s1 & s2
    return res
```

* **a)** `print(f1({'b': 2, 'a': 1, 'c': 3}, [10, 30, 20, 40]))`
* **b)** `print(f2(2003, z=2001))`
* **c)** `print(f3({"a", "b", "c"}, {"b", "k", "o"}))`

---

### Ejercicio 10

Dado el siguiente diccionario, escribe el valor que devuelven las siguientes expresiones, o `ERROR` si la expresión es incorrecta.

```python
d = {"alice": 3, "paris": 5, "france": 7, "python": 2}
```

* **a)** `d[0] + d[1]`
* **b)** `max(d)`
* **c)** `sum(a for a, _ in d.items())`
* **d)** `sorted((a, b) for a, b in d.items() if b > 4)`

---

### Ejercicio 11

Sea la siguiente definición de la `namedtuple` `RepoGit` que representa un repositorio Git:

```python
RepoGit = NamedTuple("RepoGit",
    [("nombre", str), ("propietario", str), ("lenguajes", set[str]),
     ("privado", bool), ("puntuacion", float), ("commits", list[datetime]),
     ("licencia", str)])
```

donde:

* `nombre`, es nombre del repositorio.
* `propietario`, es el nombre del usuario propietario del repositorio.
* `lenguajes`, es un conjunto con los lenguajes de programación usados en el repositorio.
* `privado`, que indica si el repositorio es privado (`True`) o público (`False`).
* `puntuacion`, es la puntuación que dan los usuarios al repositorio.
* `commits`, lista ordenada por fecha y hora con la fecha y hora de los commits realizados en el repositorio.
* `licencia`, licencia del código del repositorio, por ejemplo, `MIT`, `GPLv3` o `Propietaria`.

Sea `repos` una lista de tuplas de tipo `RepoGit`, escriba las expresiones indicadas en los siguientes apartados en una sola línea, utilizando definiciones por comprensión siempre que sea posible:

* **a)** Expresión que devuelva un conjunto con los lenguajes comunes al primer y segundo repositorio de la lista `repos`.
* **b)** Expresión que devuelva la puntuación media de los repositorios que usan Java.
* **c)** Expresión que devuelva una lista de tuplas `(nombre, num_commits)` con el nombre y el número de commits de los repositorios privados.
* **d)** Expresión que devuelva el repositorio cuyo último commit sea el más reciente. Suponga que todos los repositorios tienen al menos un commit.
* **e)** Suponga definido un diccionario `d` de tipo `dict[str, list[RepoGit]]`, cuyas claves son lenguajes de programación y los valores son listas con los repositorios que usan el lenguaje correspondiente como clave. Escriba una expresión que devuelva otro diccionario a partir de `d` en el que las claves sigan siendo los lenguajes de programación, pero los valores sean una lista con los 3 repositorios con más commits para cada lenguaje.
* **f)** Expresión que, dado un repositorio `r` de tipo `RepoGit`, devuelva una lista con los segundos transcurridos entre cada commit consecutivo. Suponga que `r` tiene al menos dos commits. Recuerde que si `f1` y `f2` son de tipo `datetime`, los segundos transcurridos entre ellas se pueden calcular como `(f2 - f1).seconds`.

---

### Ejercicio 12

Teniendo en cuenta que un ejemplo de tupla de tipo `RepoGit` es el siguiente, implemente las funciones que se especifican a continuación, especificando su cabecera con `typing`.

```python
RepoGit(nombre="DataScience101", propietario="data_ninja", lenguajes={"Python", "R"},
        privado=False, puntuacion=4.7,
        commits=[datetime(2023, 1, 15, 10, 0), datetime(2023, 3, 20, 14, 30), datetime(2023, 3, 25, 11, 45)],
        licencia="MIT")
```

* **a)** `contar_repos_por_num_lenguajes`, que recibe una lista de repositorios de tipo `RepoGit` y devuelve un diccionario en el que las claves son números enteros que representan los números de lenguajes de los repositorios, y los valores el número de repositorios que tienen ese número de lenguajes. Por ejemplo, si la función devuelve un diccionario `{3: 19, 2: 9}` habrá 19 repositorios que usan 3 lenguajes y 9 que usan 2. Implemente esta función usando un diccionario "normal".
* **b)** Implementa la misma función del apartado a) pero usando `defaultdict`.
* **c)** Implementa la misma función del apartado a) pero usando `Counter`.
* **d)** `licencia_mas_commits`, que recibe una lista de tuplas de tipo `RepoGit` y devuelve la licencia en la que se han realizado más commits.

---

### Ejercicio 13

Dadas las siguientes funciones indique qué muestra por consola la sentencia `print` especificada en cada uno de los apartados siguientes:

```python
def f1(it1, it2):
    r = []
    it1, it2 = sorted(it1), sorted(it2)
    for t in zip(it1, it2):
        r.append(t[1])
    return r[:2]

def f2(x, y=2006, z=2005):
    d = dict(enumerate(range(x, y)))
    c = Counter()
    c.update(d)
    c.update([y, z])
    return c

def f3(s1, s2):
    res = set()
    if len(s1) > len(s2):
        res = s1 - s2
    else:
        res = s1 & s2
    return res
```

* **a)** `print(f1([10, 30, 20, 40], {'b': 2, 'a': 1, 'c': 3}))`
* **b)** `print(f2(2003))`
* **c)** `print(f3({"a", "b", "c"}, {"b", "k"}))`

---

### Ejercicio 14

Dado el siguiente diccionario, escribe el valor que devuelven las siguientes expresiones, o `ERROR` si la expresión es incorrecta.

```python
d = {"albert": 3, "london": 5, "england": 7, "java": 2}
```

* **a)** `d[0] + d[1]`
* **b)** `max(d)`
* **c)** `sum(a for a, _ in d.items())`
* **d)** `sorted((a, b) for a, b in d.items() if b > 4)`

---

### Ejercicio 15

Sea `repos` una lista de tuplas de tipo `RepoGit` (definida anteriormente), escriba las expresiones indicadas en los siguientes apartados en una sola línea, utilizando definiciones por comprensión siempre que sea posible:

* **a)** Expresión que devuelva un conjunto con los lenguajes que tiene el primer repositorio de la lista `repos` y no el segundo.
* **b)** Expresión que devuelva el total de commits realizados en los repositorios que usan Java.
* **c)** Expresión que devuelva una lista de tuplas `(propietario, fecha_ultimo_commit)` con el propietario y la fecha del último commit de los repositorios públicos.
* **d)** Expresión que devuelva el repositorio que ha usado más lenguajes de programación.
* **e)** Suponga definido un diccionario `d` de tipo `dict[str, list[RepoGit]]`, cuyas claves son lenguajes de programación y los valores son listas con los repositorios que usan el lenguaje correspondiente como clave. Escriba una expresión que genere un nuevo diccionario en el que las claves sigan siendo los lenguajes de programación, pero los valores sean los tres repositorios de cada lista con el commit inicial más reciente.
* **f)** Expresión que, dado un repositorio `r` de tipo `RepoGit`, devuelva una lista con los días transcurridos entre cada commit consecutivo de ese repositorio. Suponga que `r` tiene al menos dos commits. Recuerde que si `f1` y `f2` son de tipo `datetime`, los días transcurridos entre ellas se pueden calcular como `(f2 - f1).days`.

---

### Ejercicio 16

Implemente las funciones que se especifican a continuación, especificando su cabecera con `typing`.

* **a)** `contar_commits_por_mes`, que recibe un repositorio de tipo `RepoGit` y devuelve un diccionario en el que las claves son números enteros que representan los meses, y los valores el número de commits del repositorio realizados en ese mes. Para la tupla dada como ejemplo anteriormente (`RepoGit(nombre="DataScience101", ...)`), el resultado de esta función debería ser el diccionario `{1: 1, 3: 2}`. Implemente esta función usando un diccionario "normal".
* **b)** Implementa la misma función del apartado a) pero usando `defaultdict`.
* **c)** Implementa la misma función del apartado a) pero usando `Counter`.
* **d)** `propietario_mas_lenguajes`, que recibe una lista de tuplas de tipo `RepoGit` y devuelva el nombre de propietario que ha usado más lenguajes distintos en los repositorios de los que es propietario.

---

### Ejercicio 17

Dadas las siguientes funciones indique qué muestra por consola la sentencia `print` especificada más abajo:

```python
def f1(lista, fa, fb):
    r = list()
    for ele in lista:
        if fa(ele):
            r.append(fb(ele))
    return r

def f2(s1, s2):
    res = set()
    if len(s1) % 2 == 0:
        res = s1 & s2
    if len(s2) % 2 == 0:
        res = res | (s2 - s1)
    return res

def f3(d, n=3, b=True):
    r = dict()
    for x in d:
        if (x % 2 == 0) != b:
            r[d[x]] = x
    return sorted(r.items())[:n]
```

* **a)** `print(f1([1, 2, 3, 4], fb=lambda e: e ** 2, fa=lambda e: e % 2 == 0))`
* **b)** `print(f2({'a', 'b'}, {'b', 'c', 'd'}))`
* **c)** `print(f3({2: 'D', 3: 'C', 4: 'B', 5: 'A'}, b=False))`

---

### Ejercicio 18

Sea la tupla con nombre `SerieTV`:

```python
SerieTV = NamedTuple('SerieTV', [('titulo', str), ('episodios', list[str]),
    ('generos', set[str]), ('valoracion', float), ('fecha_lanzamiento', date),
    ('num_temporadas', int), ('finalizada', bool)])
```

Donde:

* `titulo` es el título de la serie.
* `episodios` es la lista de episodios de la serie. Cada episodio es una cadena que tiene el formato `TxE-titulo`, donde `T` es el número de la temporada y `E` el del episodio. Por ejemplo, `"1x01-El Inicio"` sería el título del primer episodio de la primera temporada.
* `generos` son los géneros a los que pertenece la serie.
* `valoracion` es la valoración que dan los usuarios a la serie.
* `fecha_lanzamiento` es la fecha en la que se estrenó el primer capítulo de la serie.
* `num_temporadas` es el número de temporadas de la serie.
* `finalizada` indica si la serie ha finalizado (`True`) o sigue en emisión (`False`).

Sea `series` una lista de tuplas de tipo `SerieTV`, escriba una sola sentencia utilizando definiciones por comprensión, siempre que sea posible, para resolver los siguientes apartados:

* **a)** Calcular la suma de las valoraciones de las series que tengan `"Drama"` entre sus géneros.
* **b)** Obtener una lista con las 3 series con más episodios.
* **c)** Almacenar en una variable `dc` un diccionario contador (`Counter`) cuyas claves sean los años de estreno y los valores el número total de series finalizadas que se lanzaron en el año al que hace referencia la clave.
* **d)** Suponiendo definido el diccionario `dc` del apartado anterior, obtener un nuevo diccionario a partir de `dc`, en el que las claves sean los años, y los valores el porcentaje de series finalizadas en el año dado por la clave con respecto al número total de series.
* **e)** Escribe usando la librería `typing` la cabecera de una función llamada `serie_mas_temporadas_de_anyo`, que tome una lista de tuplas de tipo `SerieTV` y un año y devuelva una tupla con el título y el número de temporadas de la serie del año dado como parámetro que tiene más temporadas.

---

### Ejercicio 19

Teniendo en cuenta que un ejemplo de tupla de tipo `SerieTV` es el siguiente, implemente las funciones que se especifican a continuación:

```python
SerieTV(titulo="Viaje en el Tiempo", episodios=['1x01-El Portal', '1x02-El Experimento',
    '2x01-El Cambio', '2x02-El Dilema Temporal', '2x03-El Confrontamiento Final'],
    generos={"Ciencia Ficción", "Aventura"}, valoracion=4.5,
    fecha_lanzamiento=date(2023, 2, 10), num_temporadas=2, finalizada=False)
```

* **a)** `episodios_de_temporada`, que recibe una tupla de tipo `SerieTV` y devuelve un diccionario (creado con `defaultdict`) en el que las claves son las temporadas y los valores una lista con los episodios de esa temporada. Así, para la serie `"Viaje en el Tiempo"` el resultado de esta función es el diccionario: `{1: ['1x01-El Portal', '1x02-El Experimento'], 2: ['2x01-El Cambio', '2x02-El Dilema Temporal', '2x03-El Confrontamiento Final']}`. Suponga definida una función `parsea_episodio` que, dada una cadena que representa un episodio devuelve una `Tuple[int, int, str]` con la temporada, el episodio y el título del episodio.

```python
def episodios_por_temporada(serie: SerieTV) -> dict[int, list[str]]:
```

* **b)** `serie_mas_episodios_por_num_temporadas`, que recibe una lista de tuplas de tipo `SerieTV` y devuelve un diccionario (no se puede usar `defaultdict`) en el que las claves son el número total de temporadas y los valores son la serie con el número de temporadas dado por la clave con un mayor número de episodios.

```python
def serie_mas_episodios_por_num_temporadas(series: list[SerieTV]) -> dict[int, SerieTV]:
```

* **c)** `media_dias_entre_lanzamientos`, que recibe una lista de tuplas de tipo `SerieTV` y devuelve el número medio de días transcurridos entre dos lanzamientos consecutivos de series. Por ejemplo, si tenemos tres series cuyas fechas de lanzamiento son el 20/7/2022, el 5/8/2022 y el 5/10/2022, la función devuelve `38.5`, la media entre 16 y 61, que son los días transcurridos entre el lanzamiento de la primera y la segunda serie, y entre el lanzamiento de la segunda y la tercera serie, respectivamente. Recuerda que si `f1` y `f2` son fechas, para saber los días transcurridos entre ambas hemos de poner `(f2 - f1).days`.

```python
def media_dias_entre_lanzamientos(series: list[SerieTV]) -> int:
```

---

### Ejercicio 20

Dadas las siguientes funciones indique qué muestra por consola la sentencia `print` especificada más abajo:

```python
def f1(lista, fa, fb):
    r = list()
    for ele in lista:
        if fa(ele):
            r.append(fb(ele))
    return r

def f2(s1, s2):
    res = set()
    if len(s1) % 2 == 0:
        res = s1 & s2
    if len(s2) % 2 == 0:
        res = res | (s2 - s1)
    return res

def f3(d, n=3, b=True):
    r = dict()
    for x in d:
        if (x % 2 == 0) != b:
            r[d[x]] = x
    return sorted(r.items())[:n]
```

* **a)** `print(f1([1, 2, 3, 4], fb=lambda e: e ** 2, fa=lambda e: e % 2 != 0))`
* **b)** `print(f2({'b', 'c', 'd'}, {'a', 'b'}))`
* **c)** `print(f3({2: 'D', 3: 'C', 4: 'B', 5: 'A'}, b=True))`

---

### Ejercicio 21

Sea `series` una lista de tuplas de tipo `SerieTV` (definida anteriormente), escriba una sola sentencia utilizando definiciones por comprensión, siempre que sea posible, para resolver los siguientes apartados:

* **a)** Calcular la suma de las valoraciones de las series que no hayan finalizado.
* **b)** Obtener una lista con las 3 series que se han lanzado más recientemente.
* **c)** Almacenar en una variable `dc` un diccionario contador (`Counter`) cuyas claves sean los años de lanzamiento y los valores el número total de las series que tienen `"Drama"` entre sus géneros y se estrenaron en el año al que hace referencia la clave.
* **d)** Suponiendo definido el diccionario `dc` del apartado anterior, obtener un nuevo diccionario a partir de `dc`, en el que las claves sean los años, y los valores el porcentaje de series que tienen `"Drama"` entre sus géneros lanzadas en el año dado por la clave con respecto al número total de series.
* **e)** Escribe usando la librería `typing` la cabecera de una función llamada `serie_mas_episodios_de_genero`, que tome una lista de tuplas de tipo `SerieTV` y un género y devuelve una tupla con el título y el número de episodios de la serie que tiene el género dado como parámetro que tiene más episodios.

---

### Ejercicio 22

Implemente las funciones que se especifican a continuación:

* **a)** `total_episodios_por_anyo`, que recibe una lista de tuplas de tipo `SerieTV` y devuelve un diccionario (creado con `defaultdict`) en el que las claves son los años de lanzamiento y los valores el total de episodios de las series lanzadas ese año.

```python
def total_episodios_por_anyo(series: list[SerieTV]) -> dict[int, int]:
```

* **b)** `episodio_titulo_mas_largo_por_temporada`, que recibe una tupla de tipo `SerieTV` y devuelve un diccionario (no se puede usar `defaultdict`) en el que las claves son enteros que representan las temporadas y los valores los títulos de los capítulos con más caracteres de cada temporada. Así, para la serie `"Viaje en el Tiempo"` el resultado de esta función es el diccionario: `{1: 'El Experimento', 2: 'El Confrontamiento Final'}`. Suponga definida una función `parsea_episodio` que, dada una cadena que representa un episodio devuelve una `Tuple[int, int, str]` con la temporada, el episodio y el título del episodio.

```python
def episodio_titulo_mas_largo_por_temporada(serie: SerieTV) -> dict[int, str]:
```

* **c)** `menor_periodo_entre_lanzamientos`, que recibe una lista de tuplas de tipo `SerieTV` y devuelve el menor número de días transcurridos entre dos lanzamientos consecutivos de series. Por ejemplo, si tenemos tres series cuyas fechas de lanzamiento son el 20/7/2022, el 5/8/2022 y el 5/10/2022, la función devuelve `16`, el periodo menor entre lanzamientos, teniendo en cuenta que 16 y 61, son los días transcurridos entre el lanzamiento de la primera y la segunda serie, y entre el lanzamiento de la segunda y la tercera serie, respectivamente. Recuerda que si `f1` y `f2` son fechas, para saber los días transcurridos entre ambas hemos de poner `(f2 - f1).days`.

```python
def menor_periodo_entre_lanzamientos(series: list[SerieTV]) -> int:
```
