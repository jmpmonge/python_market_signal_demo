"""
Calcula indicadores basicos: SMA, EMA y RSI.
"""

from statistics import mean


def _sma(valores, periodo):
    """Calcula SMA para una lista de cierres."""
    salida = []
    for i in range(len(valores)):
        if i + 1 < periodo:
            salida.append(None)
            continue
        ventana = valores[i - periodo + 1 : i + 1]
        salida.append(mean(ventana))
    return salida


def _ema(valores, periodo):
    """Calcula EMA para una lista de cierres."""
    if not valores:
        return []
    multiplicador = 2 / (periodo + 1)
    salida = [valores[0]]
    for i in range(1, len(valores)):
        ema_actual = (valores[i] - salida[-1]) * multiplicador + salida[-1]
        salida.append(ema_actual)
    return salida


def _rsi(valores, periodo=14):
    """Calcula RSI de forma simple."""
    if len(valores) < 2:
        return [None] * len(valores)

    cambios = [0.0]
    for i in range(1, len(valores)):
        cambios.append(valores[i] - valores[i - 1])

    ganancias = [max(c, 0.0) for c in cambios]
    perdidas = [abs(min(c, 0.0)) for c in cambios]

    salida = []
    for i in range(len(valores)):
        if i < periodo:
            salida.append(None)
            continue

        g = ganancias[i - periodo + 1 : i + 1]
        p = perdidas[i - periodo + 1 : i + 1]
        prom_ganancia = mean(g)
        prom_perdida = mean(p)

        if prom_perdida == 0:
            salida.append(100.0)
            continue

        rs = prom_ganancia / prom_perdida
        salida.append(100 - (100 / (1 + rs)))
    return salida


def calcular_indicadores(filas, periodo=14):
    """Agrega campos sma, ema y rsi a cada fila."""
    if not filas:
        return []

    cierres = [fila["close"] for fila in filas]
    lista_sma = _sma(cierres, periodo)
    lista_ema = _ema(cierres, periodo)
    lista_rsi = _rsi(cierres, periodo)

    salida = []
    for i, fila in enumerate(filas):
        nueva_fila = fila.copy()
        nueva_fila["sma"] = lista_sma[i]
        nueva_fila["ema"] = lista_ema[i]
        nueva_fila["rsi"] = lista_rsi[i]
        salida.append(nueva_fila)
    return salida
