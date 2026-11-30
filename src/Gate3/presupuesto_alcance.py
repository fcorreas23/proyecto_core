"""
Bloque 33 - Presupuesto de alcance del sistema de análisis de publicaciones del complejo
Pseudomonas syringae. Ejecutar:  python src/Gate3/presupuesto_alcance.py
"""
# Tareas con tecnologia que nunca usaste cuestan mas de lo que parece
FACTOR_NOVEDAD = 1.5
# Horas de laboratorio y evidencia que quedan para el Gate 3
HORAS_DISPONIBLES = 40
# Parte reservada para pruebas, documentacion y ensayo de la defensa
RESERVA_PRUEBAS_DOCS = 0.30
# Parte reservada para imprevistos
MARGEN_IMPREVISTOS = 0.20

CAPAS_OBLIGATORIAS = {"api", "rag", "contenedor"}

# "novedad": True si la tecnologia no se uso en los Modulos 1 y 2 (FastAPI, lectura de PDF, Docker).
funcionalidades = [
    {"id": "RF-01", "horas": 3, "capa": "api",
     "nombre": "Endpoint de consulta con respuesta y fuentes",
     "tipo": "imprescindible", "novedad": True, "sistema_real": False},
    {"id": "RF-02", "horas": 2, "capa": "rag",
     "nombre": "Citas con publicacion y pagina en cada afirmacion",
     "tipo": "imprescindible", "novedad": False, "sistema_real": False},
    {"id": "RF-03", "horas": 4, "capa": "rag",
     "nombre": "Ingesta incremental de PDFs con titulo, DOI, anio y pagina",
     "tipo": "imprescindible", "novedad": True, "sistema_real": False},
    {"id": "RNF-03", "horas": 3, "capa": "contenedor",
     "nombre": "Contenedor que levanta el servicio con un comando",
     "tipo": "imprescindible", "novedad": True, "sistema_real": False},
    {"id": "RF-04", "horas": 2, "capa": "rag",
     "nombre": "Ficha estructurada de una publicacion en JSON",
     "tipo": "imprescindible", "novedad": False, "sistema_real": False},
    {"id": "RF-05", "horas": 2, "capa": "otra",
     "nombre": "Aprobacion humana antes de agregar una publicacion al indice",
     "tipo": "deseable", "novedad": False, "sistema_real": False},
    {"id": "RF-06", "horas": 3, "capa": "api",
     "nombre": "Publicaciones relacionadas para un resultado de identificacion simulado",
     "tipo": "deseable", "novedad": False, "sistema_real": False},
    {"id": "RF-07", "horas": 4, "capa": "rag",
     "nombre": "Tabla comparativa de metodos de identificacion entre publicaciones",
     "tipo": "deseable", "novedad": False, "sistema_real": False},
    {"id": "RF-08", "horas": 6, "capa": "otra",
     "nombre": "Integracion con el servicio de identificacion de P. syringae pv. syringae",
     "tipo": "deseable", "novedad": True, "sistema_real": True},
    {"id": "RF-09", "horas": 12, "capa": "otra",
     "nombre": "Interfaz web con chat y panel de fuentes",
     "tipo": "deseable", "novedad": True, "sistema_real": False},
    {"id": "RF-10", "horas": 8, "capa": "otra",
     "nombre": "Resumen en audio de las publicaciones",
     "tipo": "deseable", "novedad": True, "sistema_real": False},
]


def horas_reales(f):
    return f["horas"] * (FACTOR_NOVEDAD if f["novedad"] else 1)


def presupuesto():
    neto = 1 - RESERVA_PRUEBAS_DOCS - MARGEN_IMPREVISTOS
    return round(HORAS_DISPONIBLES * neto, 2)


def recortar(lista):
    limite = presupuesto()
    usado = 0.0
    dentro, fuera = [], []
    orden = sorted(lista, key=lambda f: (f["tipo"] != "imprescindible", horas_reales(f)))
    for f in orden:
        h = horas_reales(f)
        if f["sistema_real"]:
            fuera.append((f, "requiere datos o sistemas reales"))
        elif usado + h <= limite:
            dentro.append(f)
            usado += h
        else:
            fuera.append((f, "no cabe en el presupuesto"))
    return dentro, fuera, usado


def informe(lista):
    pedido = sum(horas_reales(f) for f in lista)
    dentro, fuera, usado = recortar(lista)
    print(f"Pedido: {pedido:.1f} h | Presupuesto: {presupuesto():.1f} h "
          f"({pedido / presupuesto():.1f} veces lo disponible)")
    print(f"\nDENTRO DEL MVP ({usado:.1f} h):")
    for f in dentro:
        print(f"  {f['id']} {f['nombre']} [{f['capa']}, {horas_reales(f):.1f} h]")
    print("\nFUERA DE ALCANCE:")
    for f, motivo in fuera:
        print(f"  {f['id']} {f['nombre']} -> {motivo}")
    faltantes = CAPAS_OBLIGATORIAS - {f["capa"] for f in dentro}
    if faltantes:
        print("\nATENCION: capas obligatorias sin cubrir:", ", ".join(sorted(faltantes)))
    else:
        print("\nLas tres capas obligatorias estan cubiertas.")


if __name__ == "__main__":
    informe(funcionalidades)
