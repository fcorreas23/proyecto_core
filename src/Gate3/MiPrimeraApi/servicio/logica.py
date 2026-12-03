"""La funcionalidad del servicio, sin nada de HTTP.

CORPUS SIMULADO: las cuatro publicaciones de abajo son ficticias (DOI 10.0000/sim-*), escritas para
que el servicio funcione sin API ni índice. Su contenido resume conocimiento general del complejo
Pseudomonas syringae, pero no cita ni reproduce artículos reales. En los hitos H1 a H3 se reemplazan
por la ingesta de PDF reales de acceso abierto y la recuperación con Chroma y Gemini; la API no cambia
mientras "responder" devuelva (texto, fuentes) y "ficha" devuelva un diccionario o None.
"""
import re
import unicodedata

PUBLICACIONES = {
    "10.0000/sim-001": {
        "titulo": "Deteccion de P. syringae pv. syringae en cerezo por PCR del gen syrB (publicacion simulada)",
        "fragmentos": [
            {"pagina": 3, "palabras": ("syrb", "pcr", "gen", "partidor", "identific", "deteccion"),
             "texto": "Los aislados de cancro bacteriano del cerezo se identificaron por PCR del gen syrB, "
                      "asociado a la sintesis de siringomicina en pv. syringae."},
            {"pagina": 5, "palabras": ("cerezo", "cancro", "sintoma"),
             "texto": "En cerezo, el cancro bacteriano se observa como lesiones con exudado gomoso en ramas y tronco."},
        ],
        "ficha": {
            "organismo": ("Pseudomonas syringae pv. syringae", 1),
            "hospedero": ("Cerezo (Prunus avium)", 2),
            "metodo_identificacion": ("PCR convencional", 3),
            "genes_o_partidores": ("syrB", 3),
            "resultado_principal": ("syrB permite distinguir pv. syringae de otros patovares del cerezo", 6),
        },
    },
    "10.0000/sim-002": {
        "titulo": "Pruebas LOPAT para pseudomonas fluorescentes fitopatogenas (publicacion simulada)",
        "fragmentos": [
            {"pagina": 2, "palabras": ("lopat", "bioquimic", "prueba", "oxidasa", "levano"),
             "texto": "Las pruebas LOPAT (levano, oxidasa, pectinolisis, arginina dihidrolasa e hipersensibilidad "
                      "en tabaco) separan a P. syringae, que es levano positivo, oxidasa negativa e induce "
                      "hipersensibilidad en tabaco, de otras pseudomonas fluorescentes."},
        ],
        "ficha": {
            "organismo": ("Pseudomonas fluorescentes fitopatogenas", 1),
            "hospedero": ("Varios hospederos", 1),
            "metodo_identificacion": ("Pruebas bioquimicas LOPAT", 2),
            "genes_o_partidores": ("No aplica (pruebas bioquimicas)", 2),
            "resultado_principal": ("El perfil LOPAT agrupa a P. syringae en un solo grupo", 4),
        },
    },
    "10.0000/sim-003": {
        "titulo": "Filogrupos del complejo Pseudomonas syringae por MLST (publicacion simulada)",
        "fragmentos": [
            {"pagina": 4, "palabras": ("mlst", "filogrup", "gyrb", "rpod", "genomoespecie", "taxonom", "clasific"),
             "texto": "El MLST con los genes gyrB, rpoD, gltA y gapA agrupa las cepas del complejo en filogrupos; "
                      "pv. syringae pertenece al filogrupo 2."},
        ],
        "ficha": {
            "organismo": ("Complejo Pseudomonas syringae", 1),
            "hospedero": ("Varios hospederos", 2),
            "metodo_identificacion": ("MLST", 3),
            "genes_o_partidores": ("gyrB, rpoD, gltA y gapA", 4),
            "resultado_principal": ("pv. syringae se ubica en el filogrupo 2", 4),
        },
    },
    "10.0000/sim-004": {
        "titulo": "Hospederos de P. syringae pv. syringae en frutales de carozo (publicacion simulada)",
        "fragmentos": [
            {"pagina": 2, "palabras": ("hospeder", "carozo", "frutal", "ciruelo", "damasco"),
             "texto": "pv. syringae causa cancro bacteriano en frutales de carozo como cerezo, ciruelo y damasco, "
                      "y tiene un rango de hospederos amplio."},
        ],
        "ficha": {
            "organismo": ("Pseudomonas syringae pv. syringae", 1),
            "hospedero": ("Cerezo, ciruelo y damasco", 2),
            "metodo_identificacion": ("Aislamiento en medio King B y LOPAT", 3),
            "genes_o_partidores": ("No aplica", 3),
            "resultado_principal": ("El patovar afecta a varios frutales de carozo", 5),
        },
    },
}

SIN_INFORMACION = "No encuentro esa informacion en las publicaciones del corpus."
MAX_FUENTES = 3


def normalizar(texto: str) -> str:
    sin_tildes = unicodedata.normalize("NFKD", texto)
    return "".join(c for c in sin_tildes if not unicodedata.combining(c)).lower()


def responder(pregunta: str) -> tuple[str, list[dict]]:
    """Devuelve (texto con citas [n], fuentes): la fuente n respalda la cita [n]."""
    texto = normalizar(pregunta)
    candidatos = []
    for doi, pub in PUBLICACIONES.items():
        for frag in pub["fragmentos"]:
            puntaje = sum(1 for palabra in frag["palabras"] if re.search(rf"\b{palabra}", texto))
            if puntaje:
                candidatos.append((puntaje, doi, pub["titulo"], frag))
    if not candidatos:
        return SIN_INFORMACION, []
    candidatos.sort(key=lambda c: -c[0])
    elegidos = candidatos[:MAX_FUENTES]
    respuesta = " ".join(f"{frag['texto']} [{n}]" for n, (_, _, _, frag) in enumerate(elegidos, start=1))
    fuentes = [{"titulo": titulo, "doi": doi, "pagina": frag["pagina"]} for _, doi, titulo, frag in elegidos]
    return respuesta, fuentes


def ficha(doi: str) -> dict | None:
    """Ficha estructurada de una publicación del corpus, o None si el DOI no está indexado."""
    pub = PUBLICACIONES.get(doi)
    if pub is None:
        return None
    campos = {nombre: {"valor": valor, "pagina": pagina} for nombre, (valor, pagina) in pub["ficha"].items()}
    return {"doi": doi, "titulo": pub["titulo"], **campos}
