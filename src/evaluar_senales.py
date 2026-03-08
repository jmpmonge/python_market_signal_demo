"""
Evalua una senal simple usando RSI y EMA.
"""

def evaluar_senal(filas):
    """Devuelve (senal, motivo) segun la ultima fila."""
    if not filas or len(filas) < 2:
        return "ESPERAR", "Datos insuficientes"

    ultima = filas[-1]
    close = ultima.get("close")
    ema = ultima.get("ema")
    rsi = ultima.get("rsi", 50)

    if rsi is None:
        rsi = 50
    if ema is None:
        ema = close
    if close is None:
        return "ESPERAR", "Datos insuficientes en ultima fila"

    # Regla simple de compra
    if rsi < 30 and close > ema:
        return "COMPRA", f"RSI bajo ({rsi:.1f}) y precio por encima de EMA"

    # Regla simple de venta
    if rsi > 70 and close < ema:
        return "VENTA", f"RSI alto ({rsi:.1f}) y precio por debajo de EMA"

    # Si no se cumple ninguna regla, esperamos
    return "ESPERAR", f"RSI {rsi:.1f} y sin confirmacion clara"
