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
| Librería `openai` con un modelo local; el proveedor se cambia por configuración | Desarrollar sin costo y poder pasar a un modelo pago sin tocar código. El docente aceptó el modelo local | Usar sólo los modelos pagos de OpenAI |
| Estructura de carpetas de la consigna: `domain/`, `application/`, `adapters/`, `config.py` | Separa las reglas de la tecnología | Organizar por tipo de archivo |

## Fuera de alcance

- Mover el auto, generar asientos o transferir dinero: el sistema sólo registra la solicitud de baja.
- Registrar bonificaciones, multas u órdenes de trabajo.
