"""La capa HTTP: un endpoint por funcionalidad, sin lógica de negocio."""
from typing import Annotated

from fastapi import FastAPI, HTTPException, Path

from servicio import logica
from servicio.errores import registrar
from servicio.esquemas import Consulta, ErrorRespuesta, FichaPublicacion, Respuesta

app = FastAPI(
    title="Análisis de publicaciones del complejo Pseudomonas syringae",
    version="0.2.0",
    description="Responde preguntas sobre una colección de publicaciones citando publicación y página, "
                "y entrega la ficha estructurada de cada publicación. Corpus simulado hasta el hito H1.",
)
registrar(app)

ERROR_404 = {404: {"model": ErrorRespuesta, "description": "La publicacion no esta indexada."}}
ERROR_422 = {422: {"model": ErrorRespuesta, "description": "Entrada invalida."}}

# Un DOI siempre empieza con "10.", un registrante de 4 a 9 dígitos, "/" y un sufijo sin espacios
PATRON_DOI = r"^10\.\d{4,9}/\S+$"


@app.get("/salud", tags=["sistema"], summary="Comprobar el servicio")
def salud():
    return {"estado": "ok"}


@app.post(
    "/consultas",
    response_model=Respuesta,
    tags=["consultas"],
    summary="Consultar las publicaciones",
    responses=ERROR_422,
)
def consultar(consulta: Consulta):
    """Devuelve la respuesta con citas [n] y la publicación y página de cada cita (RF-01, RF-02)."""
    texto, fuentes = logica.responder(consulta.pregunta)
    return Respuesta(respuesta=texto, fuentes=fuentes)


@app.get(
    "/publicaciones/{doi:path}/ficha",
    response_model=FichaPublicacion,
    tags=["publicaciones"],
    summary="Ficha estructurada de una publicación",
    responses={**ERROR_404, **ERROR_422},
)
def ficha_publicacion(
    doi: Annotated[str, Path(pattern=PATRON_DOI, description="DOI de la publicación.", examples=["10.0000/sim-001"])],
):
    """Devuelve organismo, hospedero, método, genes o partidores y resultado, cada uno con su página (RF-04)."""
    ficha = logica.ficha(doi)
    if ficha is None:
        raise HTTPException(404, "publicacion no indexada")
    return FichaPublicacion(**ficha)
