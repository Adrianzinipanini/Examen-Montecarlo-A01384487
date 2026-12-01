# Integración mediante Monte Carlo
MA2004B | Optimización Estocástica

## Abrir en Mac
1. Descomprime el ZIP. No ejecutes los archivos desde la vista previa del ZIP.
2. Abre la carpeta y haz doble clic en `Iniciar.command`.
3. La primera vez se necesita Python 3.9 o superior e internet para instalar las librerías. La aplicación se abrirá en el navegador. Si Streamlit pide correo, puedes dejarlo vacío y presionar Enter.
4. Si no se abre el navegador, utiliza la dirección `Local URL` que aparece en la terminal (normalmente http://localhost:8501).
5. No cierres la terminal mientras utilices la aplicación. Para detenerla, presiona Ctrl+C.

Si macOS no permite abrir el archivo, intenta clic derecho > Abrir. También puedes abrir Terminal, escribir `bash ` (con un espacio), arrastrar `Iniciar.command` a la terminal y presionar Enter. Este método no requiere cambiar permisos ni utilizar Homebrew.

## Archivos
- `modelo.ipynb`: notebook con el planteamiento, código, experimentos, gráficas y conclusiones.
- `modelo.py`: clases extraídas del notebook.
- `app.py`: interfaz interactiva de Streamlit.
- `requirements.txt`: librerías necesarias.
- `Iniciar.command`: lanzador de macOS.

## Uso
Selecciona una función, modifica sus parámetros y límites, elige el número de réplicas y presiona Ejecutar simulación. Los resultados incluyen integral estimada, exacta, errores, área geométrica, gráficas y datos descargables en CSV. Los coeficientes del polinomio se introducen en orden ascendente de grado y los ángulos se trabajan en radianes.

## Para publicar en Streamlit Community Cloud
Sube `app.py`, `modelo.py` y `requirements.txt` a un repositorio de GitHub y selecciona `app.py` como archivo principal al crear la aplicación. La URL de la aplicación debe generarse desde tu cuenta. Este paquete no incluye una URL pública ya desplegada.
