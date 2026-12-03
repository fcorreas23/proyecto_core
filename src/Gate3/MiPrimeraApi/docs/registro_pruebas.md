# Registro de pruebas de la API
Fecha: 2026-12-03
Servicio probado: http://127.0.0.1:8000 (cliente: httpx2)
Resultado: 16 de 16 casos cumplidos

| Caso | Descripción | Petición | Esperado | Obtenido | Resultado |
|---|---|---|---|---|---|
| V-01 | CA-01/CA-02: consulta con respuesta y cita en el corpus | POST /consultas {"pregunta": "¿Qué hospederos se describ... | 200 | 200 | PASA |
| V-02 | CA-03: consulta que el corpus no cubre | POST /consultas {"pregunta": "¿Qué variedad de manzano e... | 200 | 200 | PASA |
| V-03 | CA-06: ficha de una publicacion indexada | GET /publicaciones/10.0000/sim-001/ficha | 200 | 200 | PASA |
| V-04 | comprobacion de salud | GET /salud | 200 | 200 | PASA |
| V-05 | pregunta con espacios sobrantes: se recortan, no se rechaza | POST /consultas {"pregunta": "   ¿Qué genes se usan en l... | 200 | 200 | PASA |
| I-01 | falta el campo pregunta | POST /consultas {} | 422 | 422 | PASA |
| I-02 | pregunta vacia | POST /consultas {"pregunta": ""} | 422 | 422 | PASA |
| I-03 | pregunta solo con espacios | POST /consultas {"pregunta": "     "} | 422 | 422 | PASA |
| I-04 | pregunta de 600 caracteres | POST /consultas {"pregunta": "aaaaaaaaaaaaaaaaaaaaaaaaaa... | 422 | 422 | PASA |
| I-05 | pregunta con tipo incorrecto | POST /consultas {"pregunta": 123} | 422 | 422 | PASA |
| I-06 | cuerpo que no es JSON valido | POST /consultas {"pregunta":  | 422 | 422 | PASA |
| I-07 | DOI mal formado | GET /publicaciones/abc/ficha | 422 | 422 | PASA |
| I-08 | CA-07: DOI con formato correcto pero no indexado | GET /publicaciones/10.0000/no-indexado/ficha | 404 | 404 | PASA |
| I-09 | metodo no permitido en /consultas | GET /consultas | 405 | 405 | PASA |
| I-10 | ruta que no existe | GET /ruta-inexistente | 404 | 404 | PASA |
| I-11 | ficha pedida con POST en vez de GET | POST /publicaciones/10.0000/sim-001/ficha | 405 | 405 | PASA |
