from flask import Flask, render_template, request
from datos import estudiantes
from estadisticas import resumen, filtrar_estudiantes, niveles_logro
from graficos import generar_graficos

app = Flask(__name__)

@app.route("/")
def inicio():
    nombre = request.args.get("nombre", "").strip()
    grado = request.args.get("grado", "").strip()
    competencia = request.args.get("competencia", "").strip()

    resultados = filtrar_estudiantes(estudiantes, nombre, grado, competencia)
    datos_resumen = resumen(resultados)
    niveles = niveles_logro(resultados)

    grados = sorted({e["grado"] for e in estudiantes})
    competencias = sorted({e["competencia"] for e in estudiantes})
    generar_graficos(resultados)

    return render_template(
        "index.html",
        estudiantes=resultados,
        total=len(resultados),
        promedio=datos_resumen["promedio"],
        aprobados=datos_resumen["aprobados"],
        por_reforzar=datos_resumen["por_reforzar"],
        niveles=niveles,
        grados=grados,
        competencias=competencias,
        nombre=nombre,
        grado_seleccionado=grado,
        competencia_seleccionada=competencia
    )

if __name__ == "__main__":
    app.run(debug=True)
