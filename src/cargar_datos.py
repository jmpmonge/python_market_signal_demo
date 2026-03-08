"""
Carga datos de precios desde CSV.
"""

import csv


def cargar_precios(ruta):
    """Devuelve una lista de filas o None si hay error."""
    try:
        with open(ruta, "r", encoding="utf-8") as archivo:
            lector = csv.DictReader(archivo)
            filas = [{k.lower().strip(): v for k, v in fila.items()} for fila in lector]
        columnas_obligatorias = ["fecha", "open", "high", "low", "close", "volume"]
        if not filas:
            return None
        if not all(col in filas[0] for col in columnas_obligatorias):
            return None

        # Convertimos columnas numericas para evitar errores
        resultado = []
        columnas_texto = ["fecha"]

        for fila in filas:
            nueva_fila = {}
            try:
                for col in columnas_obligatorias:
                    if col in columnas_texto:
                        nueva_fila[col] = fila[col]
                    else:
                        nueva_fila[col] = float(fila[col])
                resultado.append(nueva_fila)
            except (TypeError, ValueError, KeyError):
                # Omitimos filas incompletas o invalidas
                continue
        return resultado if resultado else None
    except (FileNotFoundError, OSError):
        return None
