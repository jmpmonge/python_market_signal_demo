# Python Market Signal Demo

Proyecto demo publico en Python para mostrar un flujo sencillo de analisis:

1. Cargar precios desde un CSV
2. Calcular indicadores basicos (SMA, EMA, RSI)
3. Evaluar una senal simple (COMPRA, VENTA o ESPERAR)
4. Imprimir un resumen claro por consola

El objetivo es didactico y de portfolio. No es una estrategia real de inversion.

## Estructura

```text
python_market_signal_demo/
├── README.md
├── requirements.txt
├── main.py
├── .gitignore
├── data/
│   └── precios_ejemplo.csv
└── src/
    ├── config.py
    ├── cargar_datos.py
    ├── indicadores.py
    ├── evaluar_senales.py
    └── resumen.py
```

## Requisitos

- Python 3.9 o superior
- Sin dependencias externas

## Instalacion y ejecucion

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 main.py
```

## Salida esperada (ejemplo)

```text
=== Demo de Senales de Mercado ===

Filas cargadas: 51
Ultimo cierre: 50600.00

Indicadores (ultima fila):
  SMA(14): 49300.00
  EMA(14): 49301.20
  RSI(14): 100.00

Senal: ESPERAR
Motivo: RSI 100.0 y sin confirmacion clara
```

## Notas

- No usa clases, solo funciones simples y modulares.
- No requiere API externa, claves ni librerias de terceros.
- El CSV es de ejemplo y puede sustituirse por otro con las mismas columnas.
