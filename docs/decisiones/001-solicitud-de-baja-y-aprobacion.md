# 001 - Solicitud de baja: dónde se guarda y cómo se aprueba

**Estado:** aceptada

## Contexto

El ejecutivo de cuenta carga la solicitud de baja y otra persona, de backoffice, la aprueba, a veces días
después. Ninguna escritura puede ocurrir sin confirmación humana.

## Decisión

- La solicitud se guarda en la tabla `solicitudes` de SQLite.
- El checkpoint de LangGraph guarda sólo la conversación que espera una confirmación.
- Hay dos confirmaciones separadas:
  1. El ejecutivo confirma el resumen y la solicitud se guarda como `pendiente`.
  2. Backoffice revisa el cálculo actualizado y confirma su decisión.
- Quien cargó una solicitud no puede aprobarla. Lo controla el código.

## Alternativa descartada

Dejar la conversación del ejecutivo en pausa hasta que backoffice la retome. La solicitud viviría sólo en
el checkpoint: backoffice necesitaría el identificador de esa conversación y sería difícil listar las
pendientes por conductor o estado.

## Consecuencias

- Las solicitudes pendientes se consultan como cualquier otro dato del negocio.
- El cálculo se repite al aprobar, porque la deuda o la fecha pueden haber cambiado.
- Hay dos puntos de aprobación que probar en lugar de uno.
