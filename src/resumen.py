"""
Imprime un resumen claro por consola.
"""

def imprimir_resumen(filas, senal, motivo):
    """Muestra datos finales, indicadores y senal."""
    print("\n=== Demo de Senales de Mercado ===\n")
    print(f"Filas cargadas: {len(filas)}")

    ultima = filas[-1]
    close = ultima.get("close", 0)
    sma = ultima.get("sma", 0)
    ema = ultima.get("ema", 0)
    rsi = ultima.get("rsi", 50)

    # Formato simple de numeros
    def fmt(x):
        if x is None:
            return "-"
        try:
            return f"{float(x):.2f}"
        except (TypeError, ValueError):
            return "-"

    print(f"Ultimo cierre: {fmt(close)}\n")
    print("Indicadores (ultima fila):")
    print(f"  SMA(14): {fmt(sma)}")
    print(f"  EMA(14): {fmt(ema)}")
    print(f"  RSI(14): {fmt(rsi)}\n")
    print(f"Senal: {senal}")
    print(f"Motivo: {motivo}\n")
