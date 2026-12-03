"""Tabla de casos del servicio: V- son válidos, I- son inválidos.

"contiene" es un fragmento estable de la respuesta (la señal del comportamiento), no el texto completo.
Los casos que corresponden a un criterio de aceptación de la ficha lo mencionan en la descripción.
"""
LARGA = "a" * 600

CASOS = [
    {"id": "V-01", "descripcion": "CA-01/CA-02: consulta con respuesta y cita en el corpus",
     "metodo": "POST", "ruta": "/consultas",
     "json": {"pregunta": "¿Qué hospederos se describen para Pseudomonas syringae pv. syringae?"},
     "estado": 200, "contiene": '"doi":"10.0000/sim-004"'},
    {"id": "V-02", "descripcion": "CA-03: consulta que el corpus no cubre",
     "metodo": "POST", "ruta": "/consultas",
     "json": {"pregunta": "¿Qué variedad de manzano es más resistente a Erwinia amylovora?"},
     "estado": 200, "contiene": '"fuentes":[]'},
    {"id": "V-03", "descripcion": "CA-06: ficha de una publicacion indexada",
     "metodo": "GET", "ruta": "/publicaciones/10.0000/sim-001/ficha",
     "estado": 200, "contiene": '"genes_o_partidores":{"valor":"syrB"'},
    {"id": "V-04", "descripcion": "comprobacion de salud",
     "metodo": "GET", "ruta": "/salud",
     "estado": 200, "contiene": "ok"},
    {"id": "V-05", "descripcion": "pregunta con espacios sobrantes: se recortan, no se rechaza",
     "metodo": "POST", "ruta": "/consultas",
     "json": {"pregunta": "   ¿Qué genes se usan en la PCR?   "},
     "estado": 200, "contiene": "syrB"},

    {"id": "I-01", "descripcion": "falta el campo pregunta",
     "metodo": "POST", "ruta": "/consultas", "json": {},
     "estado": 422, "contiene": "entrada_invalida"},
    {"id": "I-02", "descripcion": "pregunta vacia",
     "metodo": "POST", "ruta": "/consultas", "json": {"pregunta": ""},
     "estado": 422, "contiene": "at least 3 characters"},
    {"id": "I-03", "descripcion": "pregunta solo con espacios",
     "metodo": "POST", "ruta": "/consultas", "json": {"pregunta": "     "},
     "estado": 422, "contiene": "at least 3 characters"},
    {"id": "I-04", "descripcion": "pregunta de 600 caracteres",
     "metodo": "POST", "ruta": "/consultas", "json": {"pregunta": LARGA},
     "estado": 422, "contiene": "at most 500 characters"},
    {"id": "I-05", "descripcion": "pregunta con tipo incorrecto",
     "metodo": "POST", "ruta": "/consultas", "json": {"pregunta": 123},
     "estado": 422, "contiene": "valid string"},
    {"id": "I-06", "descripcion": "cuerpo que no es JSON valido",
     "metodo": "POST", "ruta": "/consultas", "contenido": '{"pregunta": ',
     "estado": 422, "contiene": "JSON decode error"},
    {"id": "I-07", "descripcion": "DOI mal formado",
     "metodo": "GET", "ruta": "/publicaciones/abc/ficha",
     "estado": 422, "contiene": '"campo":"doi"'},
    {"id": "I-08", "descripcion": "CA-07: DOI con formato correcto pero no indexado",
     "metodo": "GET", "ruta": "/publicaciones/10.0000/no-indexado/ficha",
     "estado": 404, "contiene": "publicacion no indexada"},
    {"id": "I-09", "descripcion": "metodo no permitido en /consultas",
     "metodo": "GET", "ruta": "/consultas",
     "estado": 405, "contiene": "metodo_no_permitido"},
    {"id": "I-10", "descripcion": "ruta que no existe",
     "metodo": "GET", "ruta": "/ruta-inexistente",
     "estado": 404, "contiene": "no_encontrado"},
    {"id": "I-11", "descripcion": "ficha pedida con POST en vez de GET",
     "metodo": "POST", "ruta": "/publicaciones/10.0000/sim-001/ficha",
     "estado": 405, "contiene": "metodo_no_permitido"},
]


def ejecutar_caso(cliente, caso):
    """Envia el caso con cualquier cliente que tenga .request()."""
    if "contenido" in caso:
        r = cliente.request(
            caso["metodo"],
            caso["ruta"],
            content=caso["contenido"],
            headers={"Content-Type": "application/json"},
        )
    else:
        r = cliente.request(caso["metodo"], caso["ruta"], json=caso.get("json"))
    ok = r.status_code == caso["estado"] and caso["contiene"] in r.text
    return ok, r.status_code, r.text
