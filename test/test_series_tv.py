"""parsea_episodio (series_tv.py): imprime lo que calcula tu función y el resultado esperado."""
from comun import titulo, mostrar
from series_tv import parsea_episodio

titulo("parsea_episodio")
mostrar('parsea_episodio("1x01-El Portal")',
        lambda: parsea_episodio("1x01-El Portal"), (1, 1, "El Portal"))
mostrar('parsea_episodio("2x03-El Confrontamiento Final")',
        lambda: parsea_episodio("2x03-El Confrontamiento Final"), (2, 3, "El Confrontamiento Final"))
