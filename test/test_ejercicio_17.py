"""Ejercicio 17: imprime tu respuesta (variables respuesta_X de ejercicio_17_20.py) y lo que muestra realmente el print."""
from comun import titulo, mostrar, lo_que_muestra
import ejercicio_17_20 as ej

titulo("Ejercicio 17")
mostrar('a) print(f1([1, 2, 3, 4], fb=lambda e: e ** 2, fa=lambda e: e % 2 == 0))',
        lambda: ej.respuesta_17a, lo_que_muestra('f1([1, 2, 3, 4], fb=lambda e: e ** 2, fa=lambda e: e % 2 == 0)', vars(ej)))
mostrar("b) print(f2({'a', 'b'}, {'b', 'c', 'd'}))",
        lambda: ej.respuesta_17b, lo_que_muestra("f2({'a', 'b'}, {'b', 'c', 'd'})", vars(ej)))
mostrar("c) print(f3({2: 'D', 3: 'C', 4: 'B', 5: 'A'}, b=False))",
        lambda: ej.respuesta_17c, lo_que_muestra("f3({2: 'D', 3: 'C', 4: 'B', 5: 'A'}, b=False)", vars(ej)))
