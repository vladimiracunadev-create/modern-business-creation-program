# Riesgo macrofinanciero y continuidad: siete casos

> **Casos sintéticos y pedagógicos.** Ninguna empresa, tasa, tipo de cambio ni condición de crédito es real o
> vigente. Las cifras en pesos chilenos son supuestos para practicar el método; no son pronósticos ni
> recomendaciones. Estado de evidencia: `GUIA-PRACTICA`.

La teoría está en la [guía de riesgo macrofinanciero](../docs/23_RIESGO_MACROFINANCIERO.md). Todas las cifras
calculadas se reproducen con `python scripts/herramientas_financieras.py casos` y el CI las comprueba.

| # | Caso | Pregunta que obliga a decidir |
|---:|---|---|
| 1 | Alza del costo del crédito | ¿La cuota nueva cabe en el flujo? |
| 2 | Tecnológica con financiamiento restringido | ¿Cuánto tiempo compra cada ajuste? |
| 3 | Importadora y tipo de cambio | ¿Hasta qué tipo de cambio hay margen? |
| 4 | PYME con caída de ingresos | ¿Cuántos meses de caja quedan? |
| 5 | Dependencia de un solo banco | ¿Qué pasa si no renueva? |
| 6 | Expandir, endeudarse o conservar | ¿Qué opción sobrevive al escenario malo? |
| 7 | Continuidad en una crisis financiera | ¿En qué semana se acaba la caja? |

## Caso 1: alza del costo del crédito

**Antecedentes.** Taller metalmecánico con 12 trabajadores. Tiene un crédito de capital de trabajo que se
renueva con tasa nueva.

**Variables económicas.** Condiciones crediticias más restrictivas: la tasa mensual ofrecida pasa de 1,0 % a
1,6 % (supuesto).

**Estados financieros simplificados.**

| Balance | $ millones | Resultado y flujo mensual | $ millones |
|---|---:|---|---:|
| Caja | 6 | Ventas | 30,0 |
| Cuentas por cobrar e inventario | 54 | Costos y gastos en efectivo | 27,4 |
| Activo fijo | 80 | Flujo disponible para deuda | 2,6 |
| Deuda financiera | 60 | | |
| Proveedores | 30 | | |
| Patrimonio | 50 | | |

**Supuestos.** Monto $60.000.000, 36 cuotas fijas, flujo disponible constante.

**Cálculos.** Cuota = M · i / (1 − (1+i)^−n).

| Indicador | Tasa 1,0 % | Tasa 1,6 % |
|---|---:|---:|
| Cuota mensual | $1.992.859 | $2.205.433 |
| Cobertura del servicio de la deuda | 1,30 | 1,18 |

La cuota sube $212.574. La empresa aún paga, pero su holgura mensual baja de cerca de $607.000 a $395.000.

**Alternativas.** (a) aceptar; (b) alargar el plazo; (c) amortizar una parte con caja; (d) cotizar en otra
entidad o con garantía estatal si la empresa califica.

**Riesgos.** Alargar el plazo baja la cuota y sube los intereses totales; amortizar deja menos reserva (solo hay
$6.000.000); cambiar de entidad tarda y puede exigir garantías.

**Decisión sugerida para discutir.** Cotizar al menos dos alternativas comparando costo total, no solo cuota, y no
gastar la caja en amortizar.

**Consecuencias.** Menor margen de error: dos meses de ventas bajas pueden llevar la cobertura bajo 1.

**Seguimiento.** Cobertura mensual, tasa de cada renovación, fecha de vencimiento y días de caja.

**Información que falta.** Costo total ofrecido (comisiones, seguros, impuestos), covenants y estacionalidad.

**Evaluación.** Calcula la cobertura si el flujo disponible cae 15 % y explica qué harías y con qué evidencia.

## Caso 2: tecnológica con financiamiento de crecimiento restringido

**Antecedentes.** Software como servicio que crece y aún pierde dinero. Esperaba levantar una ronda en seis meses.

**Variables económicas.** Los inversionistas exigen más evidencia y demoran; no hay fecha cierta de cierre.

**Estados financieros simplificados.** Caja $240.000.000; ingresos mensuales $20.000.000; egresos mensuales
$50.000.000; quema neta $30.000.000; sin deuda financiera.

**Supuestos.** Quema constante. El plan de ajuste la baja a $18.000.000 sin perder ingresos (supuesto fuerte).

**Cálculos.** Meses de caja = caja / quema neta mensual.

| Escenario | Quema mensual | Meses de caja |
|---|---:|---:|
| Plan actual | $30.000.000 | 8,0 |
| Plan de ajuste | $18.000.000 | 13,3 |

**Alternativas.** Ajustar gasto; cobrar anualidades por adelantado con descuento; deuda de riesgo; ronda a menor
valoración; buscar rentabilidad.

**Riesgos.** El ajuste puede dañar producto o ventas; el prepago crea obligación de servicio; la deuda exige pago
aunque no llegue la ronda; la ronda a menor valoración diluye más.

**Decisión sugerida para discutir.** Fijar una fecha límite: si a nueve meses de caja no hay carta de intención,
se ejecuta el ajuste. Con ocho meses, esa fecha ya llegó.

**Consecuencias.** Menos crecimiento esperado a cambio de más tiempo para decidir.

**Seguimiento.** Quema neta, meses de caja, retención neta de ingresos y avance de cada inversionista.

**Información que falta.** Ingresos que dependen del gasto que se recorta y condiciones reales de la ronda.

**Evaluación.** ¿Qué quema máxima permite 18 meses de caja? Justifica qué recortarías y qué no.

## Caso 3: importadora y condiciones cambiarias

**Antecedentes.** Distribuidora de repuestos que compra en dólares y vende en pesos con lista de precios trimestral.

**Variables económicas.** Tipo de cambio supuesto de $900, $990 (+10 %) y $1.080 (+20 %) por dólar; inflación de
costos locales no modelada.

**Estados financieros simplificados.** Por embarque: compra US$100.000; venta $125.000.000; otros costos
$15.000.000. Balance: caja $20.000.000, inventario $90.000.000, deuda $50.000.000, patrimonio $60.000.000.

**Supuestos.** Precio de venta fijo y pago al proveedor posterior a la fijación del precio.

**Cálculos.** Margen = venta − USD × tipo de cambio − otros. Equilibrio = (venta − otros) / USD.

| Tipo de cambio | Margen por embarque |
|---:|---:|
| $900 | $20.000.000 |
| $990 | $11.000.000 |
| $1.080 | $2.000.000 |

El tipo de cambio de equilibrio es $1.100.

**Alternativas.** Cobertura (por ejemplo, un contrato a plazo con una entidad autorizada); cláusula de ajuste de
precio; comprar en lotes menores; proveedor en pesos; absorber.

**Riesgos.** La cobertura tiene costo y puede obligar aunque el dólar baje; el reajuste puede perder clientes; los
lotes chicos encarecen el flete.

**Decisión sugerida para discutir.** Definir qué parte de la compra comprometida se cubre y un tipo de cambio de
alerta bien antes del equilibrio.

**Consecuencias.** Margen más estable y, a veces, menor que el de no haber cubierto.

**Seguimiento.** Exposición neta en dólares, margen por embarque y distancia al equilibrio.

**Información que falta.** Costo de la cobertura, plazo entre pedido y cobro, y elasticidad de la demanda.

**Evaluación.** Recalcula el equilibrio si los otros costos suben 20 %.

## Caso 4: PYME con caída de ingresos y presión de caja

**Antecedentes.** Comercio con dos locales.

**Variables económicas.** Desaceleración: las ventas caen 25 % (supuesto de estrés).

**Estados financieros simplificados.**

| Balance | $ millones | Resultado y flujo mensual base | $ millones |
|---|---:|---|---:|
| Caja | 18 | Ventas | 40,0 |
| Inventario y por cobrar | 45 | Costo variable (55 %) | 22,0 |
| Activo fijo | 22 | Costos fijos en efectivo | 15,0 |
| Deuda financiera | 35 | Servicio de la deuda | 2,5 |
| Proveedores | 20 | Flujo mensual | 0,5 |
| Patrimonio | 30 | | |

**Supuestos.** Costo variable proporcional a la venta; sin cambios de precio ni de plazos.

**Cálculos.** Flujo base $500.000. Con caída de 25 %: −$4.000.000 mensuales y 4,5 meses de caja.

**Alternativas.** Reducir costos fijos; liquidar inventario lento; renegociar arriendo y deuda antes de atrasarse;
cerrar un local; aporte de socios.

**Riesgos.** Liquidar sacrifica margen; cerrar tiene costos laborales y contractuales; el aporte puede financiar una
pérdida estructural.

**Decisión sugerida para discutir.** Plan de 13 semanas, conversación temprana con acreedores y umbral escrito para
cerrar el local de menor contribución.

**Consecuencias.** Menor tamaño, pero posibilidad de seguir operando.

**Seguimiento.** Saldo semanal, ventas contra escenario, cobertura y atrasos.

**Información que falta.** Contribución por local, costos de salida y duración probable de la caída.

**Evaluación.** ¿Cuánto deben bajar los costos fijos para volver a flujo cero con la caída de 25 %?

## Caso 5: dependencia de un solo banco

**Antecedentes.** Constructora cuya línea, boletas de garantía y cuenta están en el mismo banco.

**Variables económicas.** El banco reduce exposición al sector; la renovación no está asegurada.

**Estados financieros simplificados.** Activos $200.000.000; deuda con el banco $70.000.000; proveedores
$50.000.000; patrimonio $80.000.000.

**Supuestos.** Una mezcla objetivo de $42.000.000, $18.000.000 y $10.000.000 en tres financistas distintos.

**Cálculos.** Índice de Herfindahl-Hirschman (HHI) = suma de los cuadrados de la participación de cada financista.

| Situación | Mayor financista | HHI |
|---|---:|---:|
| Actual | 100 % | 1,00 |
| Mezcla objetivo | 60 % | 0,45 |

**Alternativas.** Segunda entidad; factoring; cooperativa; proveedor; mantener el banco y reforzar reserva.

**Riesgos.** Diversificar suma comisiones, garantías y gestión; el factoring cuesta más de lo que parece si se usa
siempre; las garantías ya otorgadas pueden limitar nuevas líneas.

**Decisión sugerida para discutir.** Abrir la segunda relación mientras no se necesita y escalonar vencimientos.

**Consecuencias.** Algo más de costo a cambio de que una sola decisión externa no detenga la obra.

**Seguimiento.** HHI, vencimientos a 12 meses, líneas disponibles sin usar y garantías libres.

**Información que falta.** Cláusulas de aceleración, garantías generales y plazos de aviso de no renovación.

**Evaluación.** Calcula el HHI de una mezcla 50 %, 30 % y 20 % e interpreta el cambio.

## Caso 6: expansión, endeudamiento o conservación de liquidez

**Antecedentes.** Cadena de servicios evalúa abrir un tercer punto.

**Variables económicas.** Posible desaceleración; escenario de estrés con ventas 20 % menores.

**Estados financieros simplificados.**

| Opción (mensual) | Expandir con deuda | Conservar |
|---|---:|---:|
| Caja inicial | $25.000.000 | $55.000.000 |
| Ventas planificadas | $80.000.000 | $60.000.000 |
| Costo variable | 60 % | 60 % |
| Costos fijos | $24.000.000 | $18.000.000 |
| Deuda actual | $3.000.000 | $3.000.000 |
| Deuda nueva | $50.000.000 a 36 meses, 1,3 % mensual | no |

**Supuestos.** La expansión consume $30.000.000 de caja además del crédito.

**Cálculos.** En estrés: expandir deja un flujo de −$3.147.994 y 7,9 meses de caja; conservar deja −$1.800.000 y 30
meses de caja.

**Alternativas.** Expandir ahora; expandir por etapas con gatillos; conservar; asociarse.

**Riesgos.** Expandir expone la reserva; conservar puede ceder mercado; las etapas pueden salir más caras; el socio
quita control.

**Decisión sugerida para discutir.** Etapas: avanzar solo si dos trimestres cumplen ventas y cobertura definidas
antes.

**Consecuencias.** Se renuncia a velocidad para conservar la opción de decidir.

**Seguimiento.** Ventas contra plan, cobertura, meses de caja y gatillos.

**Información que falta.** Curva de maduración del local nuevo y costo de salir del arriendo.

**Evaluación.** Define dos gatillos medibles para avanzar y uno para abortar.

## Caso 7: continuidad comprometida durante una crisis financiera

**Antecedentes.** Proveedora de servicios con un cliente atrasado, una línea no renovada y proveedores que acortan
plazos.

**Variables económicas.** Contracción del crédito y menor actividad del sector.

**Estados financieros simplificados.** Caja $12.000.000. En 13 semanas se esperan cobros de $6.000.000 a
$9.000.000 y pagos de $8.000.000 a $12.000.000 por semana (serie completa en la herramienta).

**Supuestos.** El plan reduce pagos acordados desde la semana 3 y consigue $5.000.000 adicionales en la semana 4.
Ambas cosas requieren aceptación de terceros: no están aseguradas.

**Cálculos.** Sin plan, la primera semana negativa es la 5 y el saldo llega a −$12.000.000. Con plan, el saldo mínimo
es $7.000.000 y termina en $15.000.000.

**Alternativas.** Renegociar; priorizar pagos legalmente obligatorios y procesos críticos; reducir alcance; aporte;
reorganización bajo la Ley 20.720.

**Riesgos.** El plan falla si un acreedor no acepta; pagar selectivamente puede tener consecuencias legales; esperar
reduce las opciones.

**Decisión sugerida para discutir.** Activar el plan de continuidad ahora y buscar asesoría de insolvencia antes de la
semana 5. Ver el [manual de crisis](../docs/14_CRISIS_INSOLVENCY_CLOSURE.md).

**Consecuencias.** Con acuerdos, continuidad con menor escala; sin ellos, se evalúa reorganizar o liquidar.

**Seguimiento.** Saldo semanal real contra proyectado, acuerdos firmados y obligaciones laborales y tributarias.

**Información que falta.** Probabilidad de cobro del cliente atrasado y posición de cada acreedor.

**Evaluación.** Rehaz el flujo suponiendo que el aporte de $5.000.000 no llega y decide qué cambia.

## Ampliación: deuda pública

Los casos 1, 2, 3 y 6 se amplían con vencimientos, golpes simultáneos y flujo semanal en las
[tres situaciones de deuda pública](25-deuda-publica-tres-situaciones.md).

## Rúbrica común

| Criterio | Insuficiente | Logrado |
|---|---|---|
| Cálculo | cifra sin fórmula | fórmula, variables y resultado reproducible |
| Supuestos | implícitos | escritos y puestos a prueba |
| Alternativas | una sola | al menos tres, incluida no hacer nada |
| Decisión | opinión | registro con responsable, umbral y fecha de revisión |
| Límites | certeza falsa | declara qué falta y quién debe validar |

---

[← Inicio](../README.md) · [Guía de riesgo macrofinanciero](../docs/23_RIESGO_MACROFINANCIERO.md)
