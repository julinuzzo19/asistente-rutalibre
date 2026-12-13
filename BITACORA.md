# Bitácora — Asistente RutaLibre

Estado del trabajo y razonamiento de cada decisión. Las reglas de negocio están en `docs/reglas.md` y las
decisiones de arquitectura, en `docs/decisiones/`.

## Estado actual

- **Terminado:** tema, cinco manuales, tabla de reglas y PDF.
- **Diseño:** definidos los casos de uso, los datos, el proveedor de modelos y las carpetas.
- **Sigue:** puertos y capa dueña de cada regla; después agente, configuración y versiones.
- **Pendiente del autor:** validar la frase del tema con el docente y leer las reglas marcadas como
  `propuesta` en `docs/reglas.md`.

## Para retomar

**Paso en curso:** 1, diseño, punto 2 de la hoja de ruta (arquitectura). Todavía no hay código.

**Pregunta abierta:** con el auto ya devuelto, backoffice puede aprobar la solicitud o devolverla para
corregir, pero no rechazarla (Operaciones, Art. 19; regla `propuesta`). ¿Esa diferencia vive en el grafo,
en `domain/` o en la API? Hay que pensar qué pasa si alguien aprueba por una puerta que no sea el chat.

**Puertos propuestos, sin confirmar:**

| Puerto | Qué necesita el sistema | Adaptador |
|---|---|---|
| `LLMPort` | Entender la pregunta y redactar | SDK `openai` hacia Groq |
| `RetrieverPort` | Buscar artículos con documento y página | FAISS + BM25 + `bge-m3` |
| `RepositorioPort` | Leer contratos y movimientos, y guardar solicitudes | SQLite |
| `TrazasPort` | Registrar pasos, tiempo y costo | A definir |

**Después:** agente, configuración (`.env.example`) y versiones.

**Pendientes**
- Validar con el docente la frase del tema.
- Preguntar al docente si vale usar Groq: aceptó un modelo local, y la consigna pide la API de OpenAI.
  Guardar la respuesta para citarla en el README.
- ADR del proveedor de modelos. Alternativa local prevista para 8 GB de VRAM: `qwen3.5:9b` en Ollama.
- Leer las reglas marcadas como `propuesta` y confirmar el nombre RutaLibre.
- Verificar que las dependencias funcionen con Python 3.14 antes de fijar versiones.

**En otra PC:** el proyecto va dentro de la carpeta del repo `curso`, donde está la skill `tfi-paso`. La
clave de Groq va en un `.env` local, que no se versiona; `.venv` se crea de nuevo.

## Definición del sistema

> Un asistente para ejecutivos de cuenta y backoffice de una empresa de alquiler de autos a conductores de
> aplicaciones, que responde sobre las normas y procesos de todas sus áreas, y puede consultar alquileres y
> deudas, simular una baja y registrar la solicitud con aprobación humana.

## Decisiones

| Decisión | Por qué | Alternativa descartada |
|---|---|---|
| Consulta sobre cinco áreas, acción sólo sobre la baja | Sumar documentos cuesta poco; sumar acciones multiplica reglas, aprobaciones y tests | Acciones en todas las áreas |
| Empresa ficticia y corpus propio | La consigna pide documentos sin información confidencial | Usar documentación real |
| Manuales en Markdown y PDF generados por un script | El PDF da el número de página para citar; el Markdown se revisa y se corrige mejor | Editar los PDF a mano |
| Artículos numerados | Permiten cortar el texto por artículo | Texto corrido |
| Cargo por baja de 2 semanas o 1, según permanencia y aviso | Premia permanecer y avisar, sin cargos desproporcionados | Cobrar todo lo que falta de la permanencia |
| LLM `openai/gpt-oss-120b` en Groq, con la librería `openai`; URL, clave y modelo salen de `.env` | Ya se usó en el trabajo anterior y no exige placa de video. El mismo adaptador sirve para un modelo local o uno pago de OpenAI | Modelo local de 9B como opción por defecto |
| Embeddings `BAAI/bge-m3` locales | Multilingüe y ya probado con documentos en español; no se encontraron embeddings en la lista de modelos de Groq | `text-embedding-3-small`, pago |
| Estructura de carpetas de la consigna: `domain/`, `application/`, `adapters/`, `config.py` | Separa las reglas de la tecnología | Organizar por tipo de archivo |
| La solicitud de baja se guarda en una tabla, con una confirmación del ejecutivo y otra de backoffice ([ADR 001](docs/decisiones/001-solicitud-de-baja-y-aprobacion.md)) | Las pendientes se pueden consultar y ninguna escritura ocurre sin confirmación | Dejar la conversación en pausa hasta la aprobación |
| Se guardan los movimientos de la cuenta y la deuda se calcula al consultar ([ADR 002](docs/decisiones/002-cuenta-corriente-por-movimientos.md)) | Sirve para cualquier fecha, sin procesos programados | Guardar recargos y saldos |

## Modelo de datos

| Tabla | Qué guarda |
|---|---|
| `usuarios` | Nombre y rol: ejecutivo o backoffice |
| `conductores` | Nombre y documento (se enmascaran) |
| `autos` | Patente, categoría y estado |
| `contratos` | Conductor, auto, entrega, depósito, devolución y cierre de la revisión |
| `pausas` | Contrato, desde, hasta y motivo |
| `movimientos` | Cuenta corriente |
| `solicitudes` | Contrato, motivo, fecha de aviso, devolución prevista, estado, quién la cargó y quién la resolvió |

El asistente sólo escribe en `solicitudes`; el resto son datos de prueba precargados. Las tarifas viven en
`domain/`. Permanencia, cargo por baja y liquidación se calculan y no se guardan.

## Fuera de alcance

- Mover el auto, generar asientos o transferir dinero: el sistema sólo registra la solicitud de baja.
- Registrar bonificaciones, multas u órdenes de trabajo.
- Calcular o crear planes de cuotas: el asistente sólo explica la regla.
