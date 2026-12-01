#!/bin/bash
# Abre la aplicación desde su propia carpeta, sin modificar Homebrew.
set -e
cd "$(dirname "$0")"
fail() { printf '\n%s\n' "$1"; read -r -p "Presiona Enter para cerrar... " _ || true; exit 1; }
printf '\nSimulador Monte Carlo\n---------------------\n'
if ! command -v python3 >/dev/null 2>&1; then
  fail "No encuentro Python 3. Instala Python 3 desde https://www.python.org/downloads/macos/ y vuelve a abrir este archivo."
fi
python3 -c 'import sys; sys.exit(0 if sys.version_info >= (3,9) else 1)' || fail "Se necesita Python 3.9 o superior."
if [ ! -x .venv/bin/python ]; then
  printf '\nPreparando el entorno de Python...\n'
  python3 -m venv .venv || fail "No se pudo crear el entorno virtual. Revisa tu instalación de Python 3."
fi
if [ ! -f .venv/.instalado ] || ! cmp -s requirements.txt .venv/.instalado || ! .venv/bin/python -c 'import numpy,pandas,streamlit,plotly,matplotlib' >/dev/null 2>&1; then
  printf '\nInstalando las librerías (se necesita internet la primera vez)...\n'
  .venv/bin/python -m pip install -r requirements.txt || fail "No se pudieron instalar las librerías. Revisa la conexión y vuelve a abrir el lanzador."
  cp requirements.txt .venv/.instalado
fi
printf '\nAbriendo Streamlit. Si el navegador no abre, usa la dirección Local URL que se muestra abajo.\nPara cerrar la aplicación presiona Ctrl+C en esta ventana.\n\n'
export STREAMLIT_BROWSER_GATHER_USAGE_STATS=false
.venv/bin/python -m streamlit run app.py --server.address localhost || fail "Streamlit terminó con un error. Revisa el mensaje anterior."
