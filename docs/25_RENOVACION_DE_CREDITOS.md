# Endeudamiento, renovación de créditos y supervivencia

> **En una frase:** si renuevas un crédito cada año a tasas más altas, la deuda puede quedarse igual y la caja
> desaparecer.

Material educativo con cifras ficticias (`GUIA-PRACTICA`); no es asesoría financiera ni legal. Completa la
[guía de riesgo macrofinanciero](23_RIESGO_MACROFINANCIERO.md) y la de
[deuda pública y Debt-at-Risk](24_DEUDA_PUBLICA_DEBT_AT_RISK.md).

## 1. Dos niveles que no se mezclan

| Aspecto | Nivel A: Estado | Nivel B: empresa |
|---|---|---|
| Escala del ejemplo | US$6.000 millones | US$1 millón |
| Quién presta | compradores de bonos y organismos | bancos y otros acreedores |
| Precio del riesgo | spread sobre una referencia | tasa de cada oferta |
| Fuente de pago | ingresos fiscales y nueva deuda | flujo de caja y nueva deuda |

## 2. Nivel A: riesgo soberano

- **Spread soberano:** diferencia entre la tasa que paga un Estado y la de una deuda de referencia.
- **Por qué sube:** dudas sobre la capacidad o disposición de pago, recesión, mucha deuda por vencer, condiciones
  globales o inestabilidad.
- **Recesión:** caída amplia y sostenida de la actividad; baja la recaudación y suele presionar el gasto.
- **Vencimiento:** llega la fecha de devolver el capital de un bono.
- **Refinanciamiento:** se emite deuda nueva para pagar la que vence; solo esa parte toma la tasa nueva.
- **Sin acceso al crédito:** quedan reservas, ajuste fiscal, apoyo externo o renegociar.

**Ejemplo ficticio.** Deuda US$6.000 millones con cupón medio 5 %; vencen US$600 millones al año; referencia 4 % y
spread supuesto de 2, 4 y 6 puntos. Interés anual = interés anterior + monto refinanciado × (tasa nueva − cupón).

| Año | Spread | Tasa nueva | Intereses (US$ millones) | Deuda |
|---:|---:|---:|---:|---:|
| 1 | 2 % | 6 % | 306 | 6.000 |
| 2 | 4 % | 8 % | 324 | 6.000 |
| 3 | 6 % | 10 % | 354 | 6.000 |

La deuda no crece y el pago de intereses sube. Sin acceso al crédito, unas reservas de US$1.500 millones cubren
2,5 años de vencimientos, sin contar intereses.

```bash
python scripts/herramientas_financieras.py soberano
```

## 3. Del Estado a la empresa: una hipótesis, no una regla

El spread soberano **no se traspasa íntegro** a tu tasa. Si quieres suponer un traspaso, escríbelo:

`tasa ofrecida = tasa actual + traspaso × cambio del spread`, con traspaso entre 0 y 1.

Con tasa actual 6 %, spread que sube 4 puntos y traspaso 50 %, la tasa supuesta es 8 %. Con traspaso 0 % sigue en
6 %. La oferta real de un acreedor manda sobre cualquier hipótesis.

```bash
python scripts/herramientas_financieras.py transmision --tasa 0.06 --spread 0.04 --traspaso 0.5
```

## 4. Nivel B: lo que se revisa en cada renovación

| Tema | Pregunta | Dato que se pide |
|---|---|---|
| Tasa vigente y ofrecida | ¿cuánto cambia el interés? | oferta escrita |
| Rechazo | ¿qué pasa si no renueva? | caja y activos disponibles |
| Costo total | ¿qué suman intereses, comisiones y seguros? | carta de costos |
| Capacidad de pago | ¿el flujo cubre el servicio? | flujo por mes |
| Reservas | ¿cuánto no se toca? | caja mínima aprobada |
| Alternativas | ¿quién más podría financiar y cuándo? | cotizaciones |
| Reestructuración | ¿qué cuota sí cabe? | propuesta y proyección |

## 5. Fórmulas

| Indicador | Fórmula | Comentario |
|---|---|---|
| Flujo disponible | `ventas × (1 − variable) − fijos` | antes de intereses y capital |
| Interés anual | `principal × tasa` | crédito que vence al año |
| Costo financiero | `intereses + costos de renovación` | el capital devuelto no es costo |
| Capital pagado | `principal − refinanciado` | sale de caja, activos, aporte u otra entidad |
| DSCR | `flujo / (intereses + costos + capital pagado)` | lo renovado no se cuenta como pago |
| Cobertura sin renovar | `flujo / (intereses + capital que vence)` | muestra la dependencia del banco |
| Caja final | `caja + flujo − servicio + activos + aporte` | negativa significa pagos sin cubrir |
| Capital adicional | `máx(0, caja mínima − caja final)` | acumulado, no se suma año a año |
| Meses de supervivencia | `caja / (déficit anual / 12)` | solo si flujo menos intereses es negativo |
| Cuota de reestructuración | `M·i / (1 − (1+i)^−n)` | aquí i y n son anuales |

**No contar dos veces.** Un crédito renovado reemplaza al anterior: no es ingreso nuevo ni se suma a la deuda. Lo que
presta otra entidad se limita al capital que el primer acreedor no renovó.

## 6. Herramientas

```bash
python scripts/herramientas_financieras.py renovacion templates/39_renovacion_credito.csv
python scripts/herramientas_financieras.py renovacion templates/39_renovacion_credito.csv --detalle parcial
python scripts/herramientas_financieras.py vencimientos templates/41_calendario_vencimientos.csv --caja 100000
python scripts/herramientas_financieras.py liquidacion --obligaciones 1150000 \
    --activos 120000:1 250000:0.8 300000:0.5 600000:0.4
```

Las [instrucciones de las plantillas](../templates/40_instrucciones_renovacion.md) explican cada columna. El
[caso resuelto](../case-studies/26-renovacion-anual-de-credito.md) recorre diez escenarios.

## 7. Decisiones

| Señal | Decisión a evaluar | Riesgo |
|---|---|---|
| DSCR proyectado bajo 1 | actuar antes de la renovación | tardar quita alternativas |
| Caja bajo el mínimo en algún año | frenar inversión, reunir capital | perder oportunidad |
| El acreedor anticipa renovación parcial | cotizar otra entidad y calendario | tasa y garantías peores |
| La cuota propuesta no cabe en el flujo | cambiar plazo, tasa, aporte o negocio | alargar un problema |
| Ninguna combinación paga | asesoría de insolvencia temprana | deterioro de activos |

Extender plazos conviene cuando la cuota nueva cabe en el flujo y el negocio genera caja; suele aumentar los
intereses totales y no arregla una operación que pierde.

## 8. Errores frecuentes

- Creer que la deuda no empeora porque el capital no sube.
- Suponer que la renovación es automática.
- Sumar el préstamo renovado como ingreso.
- Mirar el DSCR de intereses y olvidar el vencimiento.
- Tratar el spread soberano como la tasa propia.
- Declarar insolvencia por un escenario, sin comparar activos, deudas, flujos y alternativas.

## 9. Ejercicios y rúbrica

1. ¿Qué pasa si la tasa sube de 6 % a 10 %? ¿Se pueden pagar los intereses?
2. ¿Se necesita deuda nueva para cubrir gastos anteriores?
3. ¿Qué ocurre si el banco renueva solo 50 %?
4. ¿Conviene extender el plazo?
5. ¿Cuánta caja conservar?
6. ¿Cuándo negociar una reestructuración?

Toda respuesta exige cifras. Las respuestas resueltas están en el caso.

| Criterio | Insuficiente | Logrado |
|---|---|---|
| Cálculo | sin fórmula | reproducible, con moneda y período |
| Deuda | cuenta dos veces lo renovado | separa renovado, pagado y pendiente |
| Liquidez | mira solo el interés | proyecta caja y mínimo |
| Alternativas | una | compara tres con condiciones y riesgos |
| Decisión | opinión | umbral, fecha y responsable |
| Evidencia | todo parece hecho | separa dato, hipótesis y supuesto |

## 10. Límites

Tasas anuales, un vencimiento por año, sin impuestos, tipo de cambio ni preferencias entre acreedores. La caja
negativa indica pagos que no se pueden hacer: en la realidad habría atraso, aceleración u otra reacción que el modelo
no representa. La reorganización y la liquidación se rigen por la Ley 20.720: revisa el
[manual de crisis](14_CRISIS_INSOLVENCY_CLOSURE.md) y busca asesoría.

## 11. Glosario

| Término | Definición operacional |
|---|---|
| Renovación | el acreedor reemplaza un crédito que vence por otro |
| Capital que vence | monto que debe devolverse en la fecha pactada |
| Riesgo de rechazo | posibilidad de que no renueven todo o parte |
| Reestructuración | acuerdo que cambia plazo, cuota, tasa o monto |
| Insolvencia | incapacidad de cumplir las obligaciones; requiere análisis |

---

[← Inicio](../README.md) · [Caso resuelto](../case-studies/26-renovacion-anual-de-credito.md)
