# Reglas de negocio — tabla única

Valores que comparten los manuales y el código. Si una regla cambia, se cambia primero acá.

**Origen:** `confirmada` = la definió el autor del trabajo · `propuesta` = se agregó al redactar y falta
validarla.

## Clientes

| Regla | Valor | Artículo | Origen |
|---|---|---|---|
| Aviso de baja del conductor | 5 días | 18 | confirmada |
| Conteo del aviso | Días corridos, desde el día siguiente | 19 | propuesta |
| Permanencia mínima | 3 meses | 10 | confirmada |
| Conteo de la permanencia | 90 días corridos; la entrega es el día 1 | 10 | propuesta |
| Cargo antes de la permanencia | 2 semanas, con o sin aviso | 20 | confirmada |
| Cargo después, sin aviso | 1 semana | 20 | confirmada |
| Cargo después, con aviso | Sin cargo | 20 | confirmada |
| Baja por incumplimiento del conductor | Como una baja sin aviso: 2 semanas antes de la permanencia, 1 después | 20 | confirmada |
| Casos sin cargo | Decide la empresa sin culpa del conductor; auto fuera de servicio por causa ajena al conductor | 21 | confirmada |
| Quién determina la causa del daño | Taller | 21 | propuesta |
| Crédito por días no usados | Desde el día siguiente a la devolución | 22 | confirmada |
| Días no usados de una semana impaga | También se acreditan: solo debe los días usados | 22 | propuesta |
| Baja con deuda | Permitida; la deuda pasa a cobranzas | 23 | confirmada |
| Arrepentimiento | Hasta la devolución | 24 | confirmada |
| Depósito en la baja | Retenido hasta la revisión; se descuentan daños y deuda | 25, 26 | confirmada |
| Requisitos de alta | Edad, licencia profesional, antecedentes, depósito, contrato | 4 | confirmada |
| Edad mínima | 23 años | 4 | propuesta |
| Antigüedad del certificado de antecedentes | 30 días | 4 | propuesta |
| Importe del depósito | 2 semanas de alquiler | 5 | propuesta |
| Categorías y tarifas semanales | $210.000 / $245.000 / $294.000 | 7 | propuesta |
| Semana y día de pago | Lunes a domingo; pago adelantado el lunes | 2, 8 | propuesta |
| Pausa | Reparación o enfermedad, hasta 30 días, sin alquiler | 13 a 15 | confirmada |
| Días en pausa | No cuentan para la permanencia | 11 | confirmada |
| Cambio de auto | Mismo contrato, no reinicia la permanencia, tarifa nueva | 12, 16, 17 | confirmada |
| Plazo para devolver el depósito | 10 días hábiles | 28 | propuesta |
| Aprobación de la baja | Backoffice; no puede aprobar quien la cargó | 3 | propuesta |

## Operaciones

| Regla | Valor | Artículo | Origen |
|---|---|---|---|
| Contenido de las actas | Kilometraje, combustible, documentación, accesorios, fotos y daños visibles, con firma | 5, 8 | confirmada |
| Desacuerdo con el acta | Firma en disconformidad; la devolución vale y Taller resuelve | 10 | confirmada |
| Negativa a firmar | Se asienta con un testigo | 10 | propuesta |
| Fecha que se usa en los cálculos | La del acta de devolución | 9 | propuesta |
| Devolución atrasada | Tarifa diaria hasta devolver; a los 3 días, recuperación por Flota | 16 | confirmada |
| Auto dejado fuera de una sede | No es devolución; días hasta recuperarlo más traslado | 17 | confirmada |
| Combustible, limpieza y accesorios | Tabla de importes fijos, aparte de los daños | 12, 13 | confirmada |
| Importes de la tabla | DEV-01 a DEV-08 | 12 | propuesta |
| Combustible | Se compara con el acta de entrega; no se acredita el sobrante | 14 | propuesta |
| Auto sin baja aprobada | Se recibe siempre; la fecha vale; la solicitud se carga después como baja sin aviso | 18 | confirmada |
| Auto sin baja aprobada, pero con aviso previo | Se respeta la fecha del aviso | 18 | propuesta |
| Aprobación posterior a la devolución | Backoffice aprueba o devuelve para corregir; no puede rechazar la baja | 19 | propuesta |
| Sedes y horarios | Centro y Norte; lunes a viernes de 9 a 17, sábados de 9 a 13 | 3 | propuesta |

## Taller

| Regla | Valor | Artículo | Origen |
|---|---|---|---|
| Desgaste y daño | El desgaste lo paga la empresa; golpes, roturas y mal uso, el conductor | 3 | confirmada |
| Duda entre desgaste y daño | Se considera desgaste | 5 | propuesta |
| Costo de los daños | Tabla fija para los comunes; presupuesto para el resto | 6, 7 | confirmada |
| Importes de la tabla | TAL-01 a TAL-10 | 6 | propuesta |
| Plazo de revisión | 5 días hábiles; 10 si hace falta presupuesto | 9 | confirmada |
| Reclamo por un daño | Dentro de 5 días hábiles; lo resuelve otra persona | 11 | confirmada |
| Cierre de la revisión | Aceptación del informe, vencimiento del plazo o resolución del reclamo | 2 | propuesta |
| Plazo para resolver el reclamo | 5 días hábiles | 11 | propuesta |
| Efecto del reclamo | La revisión no se cierra y el depósito sigue retenido; el importe no puede aumentar | 12 | propuesta |
| Revisión preventiva | 10.000 km o 60 días, lo que ocurra primero; la paga la empresa | 13, 14 | confirmada |
| Falta a la revisión | Paga los daños causados por esa falta | 15 | confirmada |
| Dos faltas seguidas | Incumplimiento; la baja no es automática | 16 | confirmada |
| Choque por culpa de un tercero | El conductor no paga | 18 | confirmada |
| Choque por culpa del conductor o sin determinar | Paga hasta 3 semanas de alquiler | 18, 19 | confirmada |
| Tarifa usada para el tope | La del día del choque | 19 | propuesta |
| Aviso del choque | 24 horas | 17 | propuesta |
| Auto fuera de servicio | Reparación de más de 30 días o costo que no se justifica | 22 | propuesta |
| Fuera de servicio por un choque sin responsable determinado | Se cobra el cargo por baja | 23 | confirmada |

## Flota

| Regla | Valor | Artículo | Origen |
|---|---|---|---|
| Estados del auto | Disponible, reservado, alquilado, en revisión, en reparación, en recuperación, fuera de servicio | 3 | confirmada |
| Cambios de estado permitidos | Tabla de transiciones | 4 | propuesta |
| Duración de la reserva | 48 horas, renovable una vez | 5 | propuesta |
| Vuelta a disponible | Con el cierre técnico; no la frenan un reclamo ni una deuda | 6 | confirmada |
| Límite de kilómetros | 1.500 km por semana, no acumulables | 7 | confirmada |
| Kilómetro excedente | $150 | 8 | confirmada |
| Semanas incompletas | Límite proporcional a los días, redondeado hacia arriba | 9 | propuesta |
| Diferencia entre GPS y acta | Más de 5 %: se revisa el equipo antes de cobrar | 10 | propuesta |
| Uso del GPS | Kilometraje, seguridad y recuperación; aceptado en el contrato | 11 | confirmada |
| Acceso a la ubicación | Solo Flota | 12 | propuesta |
| GPS sin señal | A las 24 horas, contacto y revisión; alterarlo es incumplimiento | 13 | propuesta |
| Recuperación | Contacto, intimación a las 24 horas, retiro o denuncia a las 72 horas | 14 | confirmada |
| Inmovilización a distancia | Solo en recuperación, detenido y con autorización de un supervisor | 18 | confirmada |

## Contable

| Regla | Valor | Artículo | Origen |
|---|---|---|---|
| Vencimiento del alquiler | El lunes en que se registra | 4 | propuesta |
| Vencimiento de daños, multas y peajes | 7 días corridos | 5 | propuesta |
| Vencimiento del saldo final | 10 días corridos | 5, 25 | propuesta |
| Orden de aplicación de pagos | Primero la deuda más antigua | 7 | confirmada |
| Recargo | Cada cargo se cancela junto con su recargo | 7 | propuesta |
| Importe del recargo | 2 % por semana completa, sobre el importe original | 10 | confirmada |
| Incumplimiento por falta de pago | 2 semanas de alquiler impagas; la baja no es automática | 12 | confirmada |
| Semanas impagas | Seguidas o no; otros cargos no cuentan | 12 | propuesta |
| Plan de cuotas | Hasta 6 semanales; aprueba backoffice; si falla una, vence todo | 14, 16 | confirmada |
| Recargos durante el plan | No se generan mientras se cumple | 15 | propuesta |
| Bonificaciones | Backoffice hasta 1 semana; por encima, responsable de Contable | 17 | confirmada |
| Corrección de cargos | Movimiento contrario con motivo y autor; no se borra | 18 | confirmada |
| Multas y peajes | Los paga quien tenía el auto, aunque lleguen después de la baja | 20, 21 | confirmada |
| Emisión de la liquidación | 3 días hábiles desde el cierre de la revisión | 23 | propuesta |
| Incobrable | 90 días sin pagos y 3 intentos de contacto; no puede volver a alquilar | 26, 27 | confirmada |
| Incobrable que paga después | La restricción se mantiene | 27 | propuesta |

## Sin definir

Nada pendiente.
