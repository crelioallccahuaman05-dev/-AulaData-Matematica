def filtrar_estudiantes(lista, nombre="", grado="", competencia=""):
    """Devuelve estudiantes que coinciden con todos los filtros activos."""
    resultados = []
    for estudiante in lista:
        coincide_nombre = nombre.lower() in estudiante["nombre"].lower()
        coincide_grado = grado == "" or estudiante["grado"] == grado
        coincide_competencia = competencia == "" or estudiante["competencia"] == competencia
        if coincide_nombre and coincide_grado and coincide_competencia:
            resultados.append(estudiante)
    return resultados

def nivel_logro(nota):
    # Escala referencial demostrativa de 0 a 20.
    if nota < 11:
        return "Inicio"
    elif nota < 14:
        return "Proceso"
    elif nota < 18:
        return "Logro esperado"
    return "Logro destacado"

def niveles_logro(lista):
    conteo = {"Inicio": 0, "Proceso": 0, "Logro esperado": 0, "Logro destacado": 0}
    for estudiante in lista:
        conteo[nivel_logro(estudiante["nota"])] += 1
    return conteo

def resumen(lista):
    if not lista:
        return {"promedio": 0, "aprobados": 0, "por_reforzar": 0}
    suma = 0
    aprobados = 0
    por_reforzar = 0
    for estudiante in lista:
        suma += estudiante["nota"]
        if estudiante["nota"] >= 11:
            aprobados += 1
        else:
            por_reforzar += 1
    return {
        "promedio": round(suma / len(lista), 1),
        "aprobados": aprobados,
        "por_reforzar": por_reforzar
    }
