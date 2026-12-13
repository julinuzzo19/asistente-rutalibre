# 002 - Cuenta corriente: se guardan los movimientos y la deuda se calcula

**Estado:** aceptada

## Contexto

El asistente tiene que responder cuánto debe un conductor y por qué. El recargo crece con cada semana
completa de atraso y los cargos equivocados no se borran: se anulan con otro movimiento.

## Decisión

- Se guardan sólo los movimientos: cargos, pagos, créditos y anulaciones.
- El saldo, qué cubrió cada pago, los recargos y las semanas impagas se calculan al consultar, en
  `domain/`, con la fecha de consulta como dato de entrada.
- Los planes de cuotas no se cargan en los datos ni se calculan. El asistente explica la regla con los
  manuales.

## Alternativa descartada

Guardar también los recargos y qué cargo cubre cada pago. La consulta sería más simple, pero haría falta un
proceso semanal y rehacer los registros al anular un cargo.

## Consecuencias

- La deuda se puede calcular para cualquier fecha; a futuro supone que no hay movimientos nuevos.
- Los tests fijan la fecha y dan siempre el mismo resultado.
- Cada consulta recorre todos los movimientos del conductor, suficiente para el volumen de este trabajo.
