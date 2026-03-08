#!/usr/bin/env python3
"""
Punto de entrada del demo.
"""

import sys
from pathlib import Path

# Permitimos importar modulos desde src/
sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

from src.config import PERIODO_INDICADORES, RUTA_CSV
from src.cargar_datos import cargar_precios
from src.evaluar_senales import evaluar_senal
from src.indicadores import calcular_indicadores
from src.resumen import imprimir_resumen


def main():
    """Ejecuta flujo completo del demo."""
    ruta_csv = str(RUTA_CSV)

    # 1) Cargar datos
    df = cargar_precios(ruta_csv)
    if not df:
        print("Error: no se pudieron cargar los datos del CSV.")
        return 1

    # 2) Calcular indicadores
    df = calcular_indicadores(df, periodo=PERIODO_INDICADORES)

    # 3) Evaluar senal
    senal, motivo = evaluar_senal(df)

    # 4) Imprimir resumen
    imprimir_resumen(df, senal, motivo)
    return 0


if __name__ == "__main__":
    sys.exit(main())
