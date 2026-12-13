# RutaLibre — Manual de Flota

**Área:** Flota
**Código:** MAN-FLO-04
**Destinatarios:** ejecutivos de cuenta, backoffice y personal de flota

Este manual explica en qué estados puede estar un auto, cómo se controla su kilometraje, para qué se usa
el GPS y cómo se recupera un auto que no fue devuelto.

> RutaLibre es una empresa ficticia. Los nombres, plazos e importes de este manual son inventados.

## CAPÍTULO 1 - CONCEPTOS GENERALES

### ART. 1 - Alcance

Flota administra los autos: su estado, su kilometraje, su GPS y su recuperación. No administra el
contrato del conductor. El estado del auto y el estado del contrato son independientes: un auto puede
estar en reparación mientras el contrato sigue vigente.

### ART. 2 - Definiciones

- **Estado del auto:** situación actual del auto. Cada auto tiene un solo estado por vez.
- **Cierre técnico:** momento en que Taller confirma que el auto no necesita más revisiones ni
  reparaciones.
- **Kilómetros excedentes:** kilómetros recorridos por encima del límite semanal.
- **Intimación:** comunicación formal que exige la devolución del auto.
- **Inmovilización:** bloqueo a distancia que impide volver a arrancar el auto.

## CAPÍTULO 2 - ESTADOS DEL AUTO

### ART. 3 - Lista de estados

| Estado | Significado | ¿Se puede entregar? |
|---|---|---|
| Disponible | Listo para alquilar | Sí |
| Reservado | Asignado a un postulante que todavía no lo retiró | Solo a ese postulante |
| Alquilado | En poder de un conductor | No |
| En revisión | Devuelto y pendiente de la revisión de Taller | No |
| En reparación | Con una orden de trabajo de reparación abierta | No |
| En recuperación | No devuelto en plazo y a cargo de Flota | No |
| Fuera de servicio | No se puede volver a alquilar | No |

### ART. 4 - Cambios de estado

| Desde | Hacia | Qué lo produce |
|---|---|---|
| Disponible | Reservado | Asignación a un postulante |
| Reservado | Alquilado | Firma del acta de entrega |
| Reservado | Disponible | Vencimiento o cancelación de la reserva |
| Alquilado | En revisión | Firma del acta de devolución |
| Alquilado | En reparación | Ingreso a Taller durante el contrato |
| Alquilado | En recuperación | 72 horas de atraso en la devolución |
| En recuperación | En revisión | Recuperación del auto |
| En revisión | En reparación | Taller encuentra trabajos pendientes |
| En revisión | Disponible | Cierre técnico sin trabajos pendientes |
| En reparación | Disponible | Cierre técnico, si el auto no tiene un contrato vigente |
| En reparación | Alquilado | Cierre técnico, si el conductor retoma el auto |
| En revisión o en reparación | Fuera de servicio | Declaración de Taller |

### ART. 5 - Vencimiento de la reserva

Una reserva dura 48 horas. Si el postulante no retira el auto en ese plazo, el auto vuelve a estar
disponible. El ejecutivo puede renovarla una sola vez.

### ART. 6 - Cuándo vuelve a estar disponible un auto devuelto

El auto vuelve a estar disponible con el cierre técnico. No lo demoran un reclamo del conductor por el
importe de los daños, una deuda ni una liquidación pendiente.

**Ejemplo.** Taller repara un espejo y hace el cierre técnico. El conductor reclama por el importe. El
auto se puede alquilar otra vez, aunque el depósito siga retenido hasta que se resuelva el reclamo.

## CAPÍTULO 3 - KILOMETRAJE

### ART. 7 - Límite semanal

El conductor puede recorrer hasta 1.500 km por semana de alquiler, de lunes a domingo. Los kilómetros que
no usa no pasan a la semana siguiente.

### ART. 8 - Cargo por kilómetros excedentes

Cada kilómetro excedente cuesta $150, en todas las categorías. El cargo se calcula al cerrar la semana y
se suma a la cuenta del conductor el lunes siguiente.

**Ejemplo.** El conductor recorrió 1.720 km en la semana. Excedió el límite por 220 km: 220 × $150 =
$33.000. Si la semana siguiente recorre 1.200 km, no recupera ese importe.

### ART. 9 - Semanas incompletas

Cuando el conductor tuvo el auto solo una parte de la semana, el límite se calcula en proporción a los
días y se redondea hacia arriba al kilómetro entero. Se aplica en la primera semana, en la última y en
las semanas con una pausa.

**Ejemplo.** El auto se devuelve un jueves, cuarto día de la semana: 1.500 × 4 / 7 = 857,1. El límite es
de 858 km. El excedente de la última semana se incluye en la liquidación de la baja.

### ART. 10 - Origen del dato

El kilometraje semanal se toma del GPS. En la entrega y en la devolución se usa el que figura en el acta.
Si la diferencia entre ambos supera el 5 %, Flota revisa el equipo antes de cobrar excedentes.

## CAPÍTULO 4 - USO DEL GPS

### ART. 11 - Finalidades

Todos los autos tienen GPS. Se usa únicamente para controlar el kilometraje, para la seguridad del auto y
del conductor, y para la recuperación. El conductor acepta estas finalidades en el contrato.

### ART. 12 - Acceso a la ubicación

Solo el personal de Flota puede consultar la ubicación de un auto. Los ejecutivos y backoffice pueden ver
el kilometraje, pero no la ubicación ni los recorridos. La ubicación no se informa a terceros, salvo por
orden de una autoridad competente.

### ART. 13 - GPS sin señal

Si un auto deja de transmitir durante 24 horas, el ejecutivo se comunica con el conductor y coordina una
revisión en Taller. Desconectar o alterar el equipo es un incumplimiento del contrato.

## CAPÍTULO 5 - RECUPERACIÓN DEL AUTO

### ART. 14 - Etapas

El plazo se cuenta desde la fecha y la hora acordadas para la devolución:

| Atraso | Acción | Responsable |
|---|---|---|
| Menos de 24 horas | Contacto con el conductor | Ejecutivo de cuenta |
| 24 horas | Intimación formal | Backoffice |
| 72 horas | Auto en recuperación: retiro o denuncia | Flota |

### ART. 15 - Retiro o denuncia

Si el auto tiene ubicación conocida, Flota organiza el retiro. Si no se puede ubicar o el conductor impide
el retiro, Flota hace la denuncia. El personal de la empresa no debe discutir con el conductor ni entrar
en una propiedad privada.

### ART. 16 - Alquiler durante la recuperación

El contrato sigue vigente y la tarifa diaria se cobra hasta el día en que se recupera el auto, según el
Manual de Operaciones, Arts. 16 y 17.

### ART. 17 - Si el conductor devuelve el auto durante el proceso

La devolución se recibe en cualquier etapa y el proceso de recuperación se cierra. Los días de atraso se
cobran igual.

## CAPÍTULO 6 - INMOVILIZACIÓN A DISTANCIA

### ART. 18 - Condiciones

Un auto solo se puede inmovilizar si se cumplen todas estas condiciones:

1. Está en estado "En recuperación".
2. Está detenido.
3. Un supervisor de Flota lo autorizó por escrito.

### ART. 19 - Casos en los que no se permite

La inmovilización no se usa por falta de pago, por kilómetros excedentes ni por faltas a la revisión
preventiva. Los ejecutivos y backoffice no pueden pedirla como forma de presión para cobrar una deuda.

### ART. 20 - Registro

Flota registra quién autorizó la inmovilización, la fecha, la hora, el motivo y el resultado. El bloqueo
se retira cuando la empresa recupera el auto.
