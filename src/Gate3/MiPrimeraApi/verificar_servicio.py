"""Ejecuta los criterios de aceptación de la ficha (docs/ficha_diseno_funcional.md, sección 4) contra el
servicio, con el cliente de pruebas de FastAPI (sin servidor).

Ejecutar desde la raíz del repositorio:  python verificar_servicio.py
"""
import re

from fastapi.testclient import TestClient

from servicio.main import app

cliente = TestClient(app)

PREGUNTA = "¿Qué hospederos se describen para Pseudomonas syringae pv. syringae?"
SIN_COBERTURA = "¿Qué variedad de manzano es más resistente a Erwinia amylovora?"
DOI_INDEXADO = "10.0000/sim-001"
CAMPOS_FICHA = ("organismo", "hospedero", "metodo_identificacion", "genes_o_partidores", "resultado_principal")
MODELOS = ("Consulta", "Fuente", "Respuesta", "CampoFicha", "FichaPublicacion")


def esquema():
    return cliente.get("/openapi.json").json()


def docs_navegables():
    r = cliente.get("/docs")
    if r.status_code != 200:
        return False, f"/docs responde {r.status_code}"
    return True, f"rutas documentadas: {sorted(esquema()['paths'])}"


def campos_documentados():
    esquemas = esquema()["components"]["schemas"]
    sin = [
        f"{nombre}.{campo}"
        for nombre in MODELOS
        for campo, datos in esquemas[nombre]["properties"].items()
        if "description" not in datos
    ]
    if sin:
        return False, f"sin descripcion: {sin}"
    return True, f"todos los campos de {len(MODELOS)} modelos tienen descripcion"


def ca_01():
    """RF-01: POST /consultas responde 200 con "respuesta" no vacía y al menos 1 fuente."""
    r = cliente.post("/consultas", json={"pregunta": PREGUNTA})
    datos = r.json()
    ok = (r.status_code == 200 and set(datos) == {"respuesta", "fuentes"}
          and datos["respuesta"].strip() != "" and len(datos["fuentes"]) >= 1)
    return ok, f"estado {r.status_code}, campos {sorted(datos)}, {len(datos.get('fuentes', []))} fuente(s)"


def ca_02():
    """RF-02: cada cita [n] apunta al elemento n de "fuentes", con titulo, doi y pagina >= 1."""
    datos = cliente.post("/consultas", json={"pregunta": PREGUNTA}).json()
    citas = sorted({int(n) for n in re.findall(r"\[(\d+)\]", datos["respuesta"])})
    fuentes = datos["fuentes"]
    ok = bool(citas) and all(1 <= n <= len(fuentes) for n in citas) and all(
        f["titulo"] and f["doi"] and f["pagina"] >= 1 for f in fuentes
    )
    return ok, f"citas {citas} -> fuentes {[(f['doi'], f['pagina']) for f in fuentes]}"


def ca_03():
    """RF-02, caso negativo: una pregunta que el corpus no cubre dice "no encuentro" y no trae fuentes."""
    datos = cliente.post("/consultas", json={"pregunta": SIN_COBERTURA}).json()
    ok = "no encuentro" in datos["respuesta"].lower() and datos["fuentes"] == []
    return ok, f"respuesta: {datos['respuesta'][:45]}..., fuentes: {datos['fuentes']}"


def ca_06():
    """RF-04: la ficha de un DOI indexado trae los 5 campos, cada uno con su pagina."""
    r = cliente.get(f"/publicaciones/{DOI_INDEXADO}/ficha")
    datos = r.json()
    ok = r.status_code == 200 and all(
        campo in datos and datos[campo]["pagina"] >= 1 for campo in CAMPOS_FICHA
    )
    return ok, f"estado {r.status_code}, campos con pagina: {[c for c in CAMPOS_FICHA if c in datos]}"


def ca_07():
    """RF-04, caso negativo: un DOI que no está indexado responde 404 con el mensaje "publicacion no indexada"."""
    r = cliente.get("/publicaciones/10.0000/no-indexado/ficha")
    datos = r.json()
    ok = r.status_code == 404 and datos.get("mensaje") == "publicacion no indexada"
    return ok, f"estado {r.status_code}, cuerpo {datos}"


COMPROBACIONES = [
    ("DOC-1", "documentacion en /docs", docs_navegables),
    ("DOC-2", "campos documentados", campos_documentados),
    ("CA-01", "consulta con respuesta y fuentes", ca_01),
    ("CA-02", "citas [n] con publicacion y pagina", ca_02),
    ("CA-03", "sin cobertura: no inventa", ca_03),
    ("CA-06", "ficha con los 5 campos y su pagina", ca_06),
    ("CA-07", "DOI no indexado: 404", ca_07),
]


def ejecutar(comprobaciones):
    cumplidas = 0
    for id_, descripcion, prueba in comprobaciones:
        try:
            ok, evidencia = prueba()
        except Exception as error:
            ok = False
            evidencia = f"error: {type(error).__name__}({error})"
        estado = "PASA " if ok else "FALLA"
        print(f"{estado} {id_} {descripcion} -> {evidencia}")
        cumplidas += 1 if ok else 0
    print(f"\n{cumplidas} de {len(comprobaciones)} comprobaciones cumplidas")
    return cumplidas == len(comprobaciones)


if __name__ == "__main__":
    raise SystemExit(0 if ejecutar(COMPROBACIONES) else 1)
