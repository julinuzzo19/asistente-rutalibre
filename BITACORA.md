# Bitácora — Asistente RutaLibre

Estado del trabajo y razonamiento de cada decisión. Las reglas de negocio están en `docs/reglas.md` y las
decisiones de arquitectura, en `docs/decisiones/`.

## Estado actual

- **Terminado:** tema, cinco manuales, tabla de reglas y PDF.
- **Sigue:** diseño, antes de escribir código. Primero casos de uso y datos; después arquitectura, agente,
  modelos, API keys y versiones.
- **Pendiente del autor:** validar la frase del tema con el docente y leer las reglas marcadas como
  `propuesta` en `docs/reglas.md`.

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

## Fuera de alcance

- Mover el auto, generar asientos o transferir dinero: el sistema sólo registra la solicitud de baja.
- Registrar bonificaciones, multas u órdenes de trabajo.
