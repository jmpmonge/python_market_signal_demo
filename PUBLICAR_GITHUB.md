# Cómo publicar en GitHub

## 1. Crear el repositorio en GitHub

1. Ve a https://github.com/new
2. Nombre: `python_market_signal_demo`
3. Descripción: `Modular Python demo: technical analysis, indicators, signal evaluation`
4. Público
5. **No** inicialices con README (ya tienes uno)
6. Crea el repositorio

## 2. Publicar desde tu Mac

```bash
cd /Users/jose/proyectos/trading_actual/python_market_signal_demo

git init
git add .
git commit -m "Initial commit: market signal demo"

git branch -M main
git remote add origin https://github.com/TU_USUARIO/python_market_signal_demo.git
git push -u origin main
```

Sustituye `TU_USUARIO` por tu usuario de GitHub.

## 3. Verificar

- Abre el repo en el navegador
- Comprueba que README se muestra bien
- Ejecuta localmente: `python3 main.py` y verifica la salida
