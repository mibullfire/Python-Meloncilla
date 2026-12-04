"""Ejercicio 20: imprime tu respuesta (variables respuesta_X de ejercicio_17_20.py) y lo que muestra realmente el print."""
from comun import titulo, mostrar, lo_que_muestra
import ejercicio_17_20 as ej

titulo("Ejercicio 20")
mostrar('a) print(f1([1, 2, 3, 4], fb=lambda e: e ** 2, fa=lambda e: e % 2 != 0))',
        lambda: ej.respuesta_20a, lo_que_muestra('f1([1, 2, 3, 4], fb=lambda e: e ** 2, fa=lambda e: e % 2 != 0)', vars(ej)))
mostrar("b) print(f2({'b', 'c', 'd'}, {'a', 'b'}))",
        lambda: ej.respuesta_20b, lo_que_muestra("f2({'b', 'c', 'd'}, {'a', 'b'})", vars(ej)))
mostrar("c) print(f3({2: 'D', 3: 'C', 4: 'B', 5: 'A'}, b=True))",
        lambda: ej.respuesta_20c, lo_que_muestra("f3({2: 'D', 3: 'C', 4: 'B', 5: 'A'}, b=True)", vars(ej)))
