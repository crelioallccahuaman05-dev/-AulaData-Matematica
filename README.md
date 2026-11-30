# AULADATA – Seguimiento del aprendizaje matemático

## Problema que aborda
La información de evaluaciones suele quedar distribuida en cuadernos o archivos separados. Esto dificulta localizar registros, comparar resultados y detectar competencias que requieren refuerzo. AulaData reúne registros demostrativos, permite filtrarlos y presenta estadísticas y gráficos.

## Tecnologías
Python 3, Flask, HTML, CSS y Matplotlib. La organización del programa retoma la estructura didáctica de la Guía 04: aplicación Flask, plantillas Jinja2, carpeta static, funciones estadísticas y gráficos.

## Instalación (Windows / VS Code)
1. Abre esta carpeta en VS Code.
2. Crea el entorno: `python -m venv venv`
3. PowerShell: `Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned`
   Git Bash: `source venv/Scripts/activate`
4. Instala: `python -m pip install -r requirements.txt`
5. Ejecuta: `python app.py`
6. Abre `http://127.0.0.1:5000`

## Archivos
- `app.py`: rutas y conexión entre datos y página web.
- `datos.py`: lista de diccionarios con datos ficticios.
- `estadisticas.py`: filtros, promedio y clasificación referencial.
- `graficos.py`: gráficos con Matplotlib.
- `templates/index.html`: interfaz y tabla.
- `static/css/style.css`: estilos.
- `static/img/`: imágenes generadas automáticamente al iniciar la aplicación.

## Personalización
Edita `datos.py` y reemplaza los ejemplos por registros autorizados. No publiques datos personales de estudiantes sin autorización. Ajusta los rangos de clasificación a los criterios oficiales que utilice la institución. Los niveles de nota de este prototipo son referenciales, no equivalen automáticamente a una valoración oficial del CNEB.

## Alcances y límites
El prototipo muestra y analiza datos de ejemplo en memoria. No incluye inicio de sesión, base de datos, exportación de reportes ni sincronización entre equipos. Para uso institucional real se recomienda incorporar autenticación, permisos, almacenamiento seguro, copias de respaldo y validación de los criterios de evaluación.
