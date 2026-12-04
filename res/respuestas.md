# Respuestas

## Ejercicio 1

**a)**
```python
alquileres[0].tipos_pago & alquileres[-1].tipos_pago
```

**b)**
```python
sum(a.distancia for a in alquileres if not a.bonificado)
```

**c)**
```python
sorted(alquileres, key=lambda a: a.bateria.inicio - a.bateria.fin, reverse=True)[:3]
```

**d)**
```python
Counter(a.periodo.inicio.hour for a in alquileres)
```

**e)**
```python
{mes: max(lista, key=lambda a: a.periodo.fin - a.periodo.inicio) for mes, lista in d.items()}
```

**f)**
```python
sum((f2 - f1).days for f1, f2 in zip(alquileres[0].infracciones, alquileres[0].infracciones[1:])) / (len(alquileres[0].infracciones) - 1)
```

---

## Ejercicio 2

**a)**
```python
def infracciones_por_usuario(alquileres: list[AlquilerPatinete]) -> dict[str, set[date]]:
    res = defaultdict(set)
    for a in alquileres:
        for f in a.infracciones:
            res[a.nombre].add(f)
    return res
```

**b)**
```python
def usuario_mas_infractor(alquileres: list[AlquilerPatinete]) -> str:
    d = infracciones_por_usuario(alquileres)
    return max(d, key=lambda usuario: len(d[usuario]))
```

**c)**
```python
def tiempo_total_por_usuario(alquileres: list[AlquilerPatinete],
                             tarifa: Optional[str] = None) -> dict[str, float]:
    res = {}
    for a in alquileres:
        if tarifa is None or a.tarifa == tarifa:
            duracion = (a.periodo.fin - a.periodo.inicio).total_seconds()
            res[a.nombre] = res.get(a.nombre, 0) + duracion
    return res

def usuarios_mas_tiempo_total_alquiler(alquileres: list[AlquilerPatinete],
                                       tarifa: Optional[str] = None,
                                       n: int = 3) -> list[tuple[str, float]]:
    d = tiempo_total_por_usuario(alquileres, tarifa)
    return sorted(d.items(), key=lambda t: t[1], reverse=True)[:n]
```

---

## Ejercicio 3

**a)** `Counter({1: 2, 2: 1, 3: 1})`

**b)** `{2: 6, 4: 12}`

**c)** `[(1, 'x'), (3, 'y')]`

---

## Ejercicio 4

**a)** `1`

**b)** `(0, 4)`

**c)** `ERROR`

**d)** `[('azul', (0, 4)), ('verde', (2, 2))]`

---

## Ejercicio 5

**a)**
```python
alquileres[0].tipos_pago ^ alquileres[-1].tipos_pago
```

**b)**
```python
sum(a.distancia for a in alquileres if a.bonificado) / len([a for a in alquileres if a.bonificado])
```

**c)**
```python
sorted(alquileres, key=lambda a: a.periodo.fin - a.periodo.inicio, reverse=True)[:3]
```

**d)**
```python
Counter(a.periodo.inicio.hour for a in alquileres)
```

**e)**
```python
{anyo: min(lista, key=lambda a: a.bateria.inicio - a.bateria.fin) for anyo, lista in d.items()}
```

**f)**
```python
[(f1, (f2 - f1).days) for f1, f2 in zip(alquileres[0].infracciones, alquileres[0].infracciones[1:])]
```

---

## Ejercicio 6

**a)**
```python
def usuarios_por_fecha_infraccion(alquileres: list[AlquilerPatinete]) -> dict[date, set[str]]:
    res = defaultdict(set)
    for a in alquileres:
        for f in a.infracciones:
            res[f].add(a.nombre)
    return res
```

**b)**
```python
def fecha_mas_infracciones(alquileres: list[AlquilerPatinete]) -> date:
    d = usuarios_por_fecha_infraccion(alquileres)
    return max(d, key=lambda f: len(d[f]))
```

**c)**
```python
def tiempo_total_por_usuario(alquileres: list[AlquilerPatinete],
                             tarifa: Optional[str] = None) -> dict[str, float]:
    res = {}
    for a in alquileres:
        if tarifa is None or a.tarifa == tarifa:
            duracion = (a.periodo.fin - a.periodo.inicio).total_seconds()
            res[a.nombre] = res.get(a.nombre, 0) + duracion
    return res

def usuarios_mas_tiempo_total_alquiler(alquileres: list[AlquilerPatinete],
                                       tarifa: Optional[str] = None,
                                       n: int = 3) -> list[tuple[str, float]]:
    d = tiempo_total_por_usuario(alquileres, tarifa)
    return sorted(d.items(), key=lambda t: t[1], reverse=True)[:n]
```

---

## Ejercicio 7

**a)** `Counter({2: 2, 1: 1, 3: 1})`

**b)** `{1: 1, 3: 9, 5: 25}`

**c)** `[(1, 'x'), (3, 'y')]`

---

## Ejercicio 8

**a)** `2`

**b)** `(2, 1)`

**c)** `ERROR`

**d)** `[('ana', (1, 2)), ('eva', (2, 1))]`

---

## Ejercicio 9

**a)** `[10, 20]`

**b)** `Counter({2: 2005, 1: 2004, 0: 2003, 2006: 1, 2001: 1})`

**c)** `{'b'}`

---

## Ejercicio 10

**a)** `ERROR`

**b)** `'python'`

**c)** `ERROR`

**d)** `[('france', 7), ('paris', 5)]`

---

## Ejercicio 11

**a)**
```python
repos[0].lenguajes & repos[1].lenguajes
```

**b)**
```python
sum(r.puntuacion for r in repos if "Java" in r.lenguajes) / len([r for r in repos if "Java" in r.lenguajes])
```

**c)**
```python
[(r.nombre, len(r.commits)) for r in repos if r.privado]
```

**d)**
```python
max(repos, key=lambda r: r.commits[-1])
```

**e)**
```python
{lenguaje: sorted(lista, key=lambda r: len(r.commits), reverse=True)[:3] for lenguaje, lista in d.items()}
```

**f)**
```python
[(f2 - f1).seconds for f1, f2 in zip(r.commits, r.commits[1:])]
```

---

## Ejercicio 12

**a)**
```python
def contar_repos_por_num_lenguajes(repos: list[RepoGit]) -> dict[int, int]:
    res = {}
    for r in repos:
        clave = len(r.lenguajes)
        if clave in res:
            res[clave] += 1
        else:
            res[clave] = 1
    return res
```

**b)**
```python
def contar_repos_por_num_lenguajes_defaultdict(repos: list[RepoGit]) -> dict[int, int]:
    res = defaultdict(int)
    for r in repos:
        res[len(r.lenguajes)] += 1
    return res
```

**c)**
```python
def contar_repos_por_num_lenguajes_counter(repos: list[RepoGit]) -> dict[int, int]:
    return Counter(len(r.lenguajes) for r in repos)
```

**d)**
```python
def licencia_mas_commits(repos: list[RepoGit]) -> str:
    res = defaultdict(int)
    for r in repos:
        res[r.licencia] += len(r.commits)
    return max(res, key=res.get)
```

---

## Ejercicio 13

**a)** `['a', 'b']`

**b)** `Counter({2: 2005, 1: 2004, 0: 2003, 2006: 1, 2005: 1})`

**c)** `{'a', 'c'}`

---

## Ejercicio 14

**a)** `ERROR`

**b)** `'london'`

**c)** `ERROR`

**d)** `[('england', 7), ('london', 5)]`

---

## Ejercicio 15

**a)**
```python
repos[0].lenguajes - repos[1].lenguajes
```

**b)**
```python
sum(len(r.commits) for r in repos if "Java" in r.lenguajes)
```

**c)**
```python
[(r.propietario, r.commits[-1]) for r in repos if not r.privado]
```

**d)**
```python
max(repos, key=lambda r: len(r.lenguajes))
```

**e)**
```python
{lenguaje: sorted(lista, key=lambda r: r.commits[0], reverse=True)[:3] for lenguaje, lista in d.items()}
```

**f)**
```python
[(f2 - f1).days for f1, f2 in zip(r.commits, r.commits[1:])]
```

---

## Ejercicio 16

**a)**
```python
def contar_commits_por_mes(repo: RepoGit) -> dict[int, int]:
    res = {}
    for c in repo.commits:
        if c.month in res:
            res[c.month] += 1
        else:
            res[c.month] = 1
    return res
```

**b)**
```python
def contar_commits_por_mes_defaultdict(repo: RepoGit) -> dict[int, int]:
    res = defaultdict(int)
    for c in repo.commits:
        res[c.month] += 1
    return res
```

**c)**
```python
def contar_commits_por_mes_counter(repo: RepoGit) -> dict[int, int]:
    return Counter(c.month for c in repo.commits)
```

**d)**
```python
def propietario_mas_lenguajes(repos: list[RepoGit]) -> str:
    res = defaultdict(set)
    for r in repos:
        res[r.propietario] |= r.lenguajes
    return max(res, key=lambda p: len(res[p]))
```

---

## Ejercicio 17

**a)** `[4, 16]`

**b)** `{'b'}`

**c)** `[('B', 4), ('D', 2)]`

---

## Ejercicio 18

**a)**
```python
sum(s.valoracion for s in series if "Drama" in s.generos)
```

**b)**
```python
sorted(series, key=lambda s: len(s.episodios), reverse=True)[:3]
```

**c)**
```python
dc = Counter(s.fecha_lanzamiento.year for s in series if s.finalizada)
```

**d)**
```python
{anyo: n * 100 / len(series) for anyo, n in dc.items()}
```

**e)**
```python
def serie_mas_temporadas_de_anyo(series: list[SerieTV], anyo: int) -> tuple[str, int]:
```

---

## Ejercicio 19

**parsea_episodio** (se da por definida en el enunciado)
```python
def parsea_episodio(episodio: str) -> Tuple[int, int, str]:
    numeros, titulo = episodio.split("-", 1)
    temporada, capitulo = numeros.split("x")
    return int(temporada), int(capitulo), titulo
```

**a)**
```python
def episodios_por_temporada(serie: SerieTV) -> dict[int, list[str]]:
    res = defaultdict(list)
    for e in serie.episodios:
        temporada, _, _ = parsea_episodio(e)
        res[temporada].append(e)
    return res
```

**b)**
```python
def serie_mas_episodios_por_num_temporadas(series: list[SerieTV]) -> dict[int, SerieTV]:
    res = {}
    for s in series:
        clave = s.num_temporadas
        if clave not in res or len(s.episodios) > len(res[clave].episodios):
            res[clave] = s
    return res
```

**c)**
```python
def media_dias_entre_lanzamientos(series: list[SerieTV]) -> int:
    fechas = sorted(s.fecha_lanzamiento for s in series)
    dias = [(f2 - f1).days for f1, f2 in zip(fechas, fechas[1:])]
    return sum(dias) / len(dias)
```

---

## Ejercicio 20

**a)** `[1, 9]`

**b)** `{'a'}`

**c)** `[('A', 5), ('C', 3)]`

---

## Ejercicio 21

**a)**
```python
sum(s.valoracion for s in series if not s.finalizada)
```

**b)**
```python
sorted(series, key=lambda s: s.fecha_lanzamiento, reverse=True)[:3]
```

**c)**
```python
dc = Counter(s.fecha_lanzamiento.year for s in series if "Drama" in s.generos)
```

**d)**
```python
{anyo: n * 100 / len(series) for anyo, n in dc.items()}
```

**e)**
```python
def serie_mas_episodios_de_genero(series: list[SerieTV], genero: str) -> tuple[str, int]:
```

---

## Ejercicio 22

**a)**
```python
def total_episodios_por_anyo(series: list[SerieTV]) -> dict[int, int]:
    res = defaultdict(int)
    for s in series:
        res[s.fecha_lanzamiento.year] += len(s.episodios)
    return res
```

**b)**
```python
def episodio_titulo_mas_largo_por_temporada(serie: SerieTV) -> dict[int, str]:
    res = {}
    for e in serie.episodios:
        temporada, _, titulo = parsea_episodio(e)
        if temporada not in res or len(titulo) > len(res[temporada]):
            res[temporada] = titulo
    return res
```

**c)**
```python
def menor_periodo_entre_lanzamientos(series: list[SerieTV]) -> int:
    fechas = sorted(s.fecha_lanzamiento for s in series)
    return min((f2 - f1).days for f1, f2 in zip(fechas, fechas[1:]))
```
