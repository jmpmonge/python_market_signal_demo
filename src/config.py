"""
Configuracion basica del proyecto demo.
"""

from pathlib import Path


# Ruta base del proyecto
BASE_DIR = Path(__file__).resolve().parent.parent

# Ruta del CSV de ejemplo
RUTA_CSV = BASE_DIR / "data" / "precios_ejemplo.csv"

# Parametros simples de indicadores
PERIODO_INDICADORES = 14
