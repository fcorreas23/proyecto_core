# MiPrimeraApi: servicio FastAPI de la Unidad 3.2 (Bloques 35 y 36)

Servicio que responde preguntas sobre publicaciones del complejo *Pseudomonas syringae* citando la
publicación y la página, y que entrega la ficha estructurada de cada publicación. Aplica los criterios
de aceptación de `docs/ficha_diseno_funcional.md` (raíz de `proyecto_core`).

> **Corpus simulado.** `servicio/logica.py` usa cuatro publicaciones ficticias (DOI `10.0000/sim-*`)
> para que el servicio funcione sin API ni índice.

`main.py` (en esta carpeta) es la API de práctica de la primera lección y no forma parte del servicio.

## Estructura

```
MiPrimeraApi/              <- todos los comandos se ejecutan desde aquí
  servicio/
    esquemas.py            contrato: modelos Pydantic con descripciones y restricciones
    logica.py              funcionalidad (corpus simulado), sin nada de HTTP
    errores.py             formato de error común: {"codigo", "mensaje", "campos"}
    main.py                capa HTTP: un endpoint por funcionalidad
  verificar_servicio.py    criterios de aceptación de la ficha (Bloque 35)
  casos.py                 tabla de casos válidos e inválidos (Bloque 36)
  tests/test_api.py        la tabla, desde dentro con pytest
  cliente_externo.py       la tabla, desde fuera con httpx2
  registrar_pruebas.py     comprueba la cobertura y escribe docs/registro_pruebas.md
```

## Arrancar el servicio

Con el entorno virtual de `proyecto_core` activo (las librerías están en su `requirements.txt`):

```bash
cd src/Gate3/MiPrimeraApi
uvicorn servicio.main:app --reload
```

Documentación interactiva: http://127.0.0.1:8000/docs

| Endpoint | Qué hace |
|---|---|
| `GET /salud` | Comprueba que el servicio está arriba. |
| `POST /consultas` | Recibe `{"pregunta": "..."}` (3 a 500 caracteres) y devuelve `respuesta` con citas `[n]` y `fuentes` con título, DOI y página. |
| `GET /publicaciones/{doi}/ficha` | Ficha estructurada; 404 si el DOI no está indexado y 422 si no tiene formato de DOI. |

## Pruebas (desde esta carpeta)

```bash
python verificar_servicio.py        # criterios de aceptación de la ficha (sin servidor)
python -m pytest -q                 # tabla de casos, desde dentro
python cliente_externo.py           # la misma tabla contra el servicio en marcha
python registrar_pruebas.py         # comprueba la cobertura y escribe docs/registro_pruebas.md
```

`cliente_externo.py` y `registrar_pruebas.py` necesitan el servicio arrancado en otra terminal.
