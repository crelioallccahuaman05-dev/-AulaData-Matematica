import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from estadisticas import niveles_logro

def generar_graficos(lista):
    os.makedirs("static/img", exist_ok=True)
    # Gráfico de barras por competencia: promedio de notas.
    acumulados = {}
    cantidades = {}
    for e in lista:
        c = e["competencia"].replace("Resuelve problemas de ", "")
        acumulados[c] = acumulados.get(c, 0) + e["nota"]
        cantidades[c] = cantidades.get(c, 0) + 1
    etiquetas = list(acumulados.keys())
    promedios = [round(acumulados[k] / cantidades[k], 1) for k in etiquetas]
    plt.figure(figsize=(10, 4.8))
    if etiquetas:
        barras = plt.bar(etiquetas, promedios)
        plt.bar_label(barras, fmt="%.1f")
        plt.ylim(0, 20)
    else:
        plt.text(0.5, 0.5, "Sin datos para graficar", ha="center")
    plt.title("Promedio por competencia matemática")
    plt.ylabel("Promedio (escala 0–20)")
    plt.xticks(rotation=18, ha="right")
    plt.tight_layout()
    plt.savefig("static/img/promedios.png", dpi=140)
    plt.close()

    conteo = niveles_logro(lista)
    plt.figure(figsize=(8, 4.5))
    plt.bar(list(conteo.keys()), list(conteo.values()))
    plt.title("Estudiantes por nivel de logro")
    plt.ylabel("Cantidad de estudiantes")
    plt.tight_layout()
    plt.savefig("static/img/niveles.png", dpi=140)
    plt.close()
