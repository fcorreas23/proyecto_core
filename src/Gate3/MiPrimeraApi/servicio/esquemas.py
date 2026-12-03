"""El contrato del servicio: qué entra y qué sale de cada endpoint."""
from pydantic import BaseModel, ConfigDict, Field


class Consulta(BaseModel):
    # Recorta espacios antes de validar: "   " queda vacía y se rechaza
    model_config = ConfigDict(str_strip_whitespace=True)

    # 500 caracteres como máximo: cada consulta real termina en una llamada al modelo, que se paga por token
    pregunta: str = Field(
        min_length=3,
        max_length=500,
        description="Pregunta sobre las publicaciones del complejo Pseudomonas syringae, entre 3 y 500 caracteres.",
        examples=["¿Qué genes se usan para identificar Pseudomonas syringae pv. syringae por PCR?"],
    )


class Fuente(BaseModel):
    titulo: str = Field(description="Título de la publicación citada.")
    doi: str = Field(description="DOI de la publicación citada.")
    pagina: int = Field(ge=1, description="Página del archivo PDF de donde sale la afirmación (1 = primera página).")


class Respuesta(BaseModel):
    respuesta: str = Field(
        description="Texto de la respuesta; cada afirmación lleva su cita [n], que apunta al elemento n de 'fuentes'."
    )
    fuentes: list[Fuente] = Field(
        description="Publicaciones y páginas que respaldan la respuesta, en el orden de las citas; vacía si no hay."
    )


class CampoFicha(BaseModel):
    valor: str = Field(description="Dato extraído de la publicación.")
    pagina: int = Field(ge=1, description="Página del archivo PDF de donde sale el dato.")


class FichaPublicacion(BaseModel):
    doi: str = Field(description="DOI de la publicación.")
    titulo: str = Field(description="Título de la publicación.")
    organismo: CampoFicha = Field(description="Organismo o patovar estudiado.")
    hospedero: CampoFicha = Field(description="Planta hospedera de los aislados.")
    metodo_identificacion: CampoFicha = Field(description="Método usado para identificar los aislados.")
    genes_o_partidores: CampoFicha = Field(description="Genes marcadores o partidores de PCR usados.")
    resultado_principal: CampoFicha = Field(description="Resultado principal de la publicación.")


class CampoInvalido(BaseModel):
    campo: str = Field(description="Campo que no cumple la regla.")
    problema: str = Field(description="Qué regla incumple.")


class ErrorRespuesta(BaseModel):
    codigo: str = Field(description="Código estable del error, para comparar desde un programa.")
    mensaje: str = Field(description="Explicación legible del error.")
    campos: list[CampoInvalido] | None = Field(default=None, description="Detalle por campo, solo en errores 422.")
