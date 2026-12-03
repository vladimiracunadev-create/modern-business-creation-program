# Deuda pública y Debt-at-Risk para decidir en la empresa

> **En una frase:** Debt-at-Risk dice cuán alta podría llegar la deuda pública en un escenario malo; no dice qué tasa
> te cobrará tu banco. Úsalo como motivo para preparar escenarios propios, no como pronóstico de tu empresa.

Complementa la [guía de riesgo macrofinanciero](23_RIESGO_MACROFINANCIERO.md). No es un curso de econometría ni
asesoría financiera. Fecha de consulta de fuentes: **2026-12-03**.

## 1. Qué es evidencia y qué no

| Nivel | Qué contiene | Cómo usarlo |
|---|---|---|
| Evidencia macroeconómica publicada | resultados sobre deuda pública de países | contexto, siempre con fuente y fecha |
| Interpretación formativa | lo que este programa propone aprender de ella | criterio para preguntar |
| Hipótesis de transmisión | caminos por los que podría llegar a una empresa | vigilar, no dar por hechos |
| Escenario sintético | shocks inventados y declarados | practicar y probar decisiones |
| Decisión posible | alternativas con sus riesgos | no es una recomendación universal |

## 2. Deuda pública y deuda de una empresa

La deuda pública es lo que el Estado debe. Se financia sobre todo emitiendo bonos y con préstamos, y se paga con
ingresos fiscales y nueva deuda. Suele expresarse como proporción del producto interno bruto (PIB).

| Aspecto | Deuda pública | Deuda de una empresa |
|---|---|---|
| Quién debe | el Estado | la sociedad y, si hay avales, sus dueños |
| Medida habitual | deuda / PIB | cobertura del servicio de la deuda y deuda sobre patrimonio |
| Fuente de pago | impuestos, otros ingresos, refinanciamiento | flujo de caja del negocio |
| Si no se puede pagar | crisis fiscal, renegociación | renegociación, reorganización o liquidación |

## 3. Qué estudia Debt-at-Risk

El documento de trabajo [Debt-at-Risk](https://www.imf.org/en/publications/wp/issues/2025/05/05/debt-at-risk-566595)
(Furceri, Giannone, Kisat, Lam y Li, FMI, 2025; [DOI](https://doi.org/10.5089/9798229010122.001)) propone mirar toda
la distribución de la deuda pública futura y no solo la proyección central. Según el resumen oficial de la página:

- usa una regresión de cuantiles en panel de países, con condiciones macrofinancieras y políticas actuales;
- las condiciones financieras, la deuda inicial y el crecimiento anticipan el nivel esperado y la incertidumbre de la
  deuda, con más fuerza en la cola alta;
- en un escenario severo (percentil 95), la deuda pública mundial podría quedar cerca de 20 puntos del PIB sobre lo
  proyectado cuando se publicó;
- la deuda inicial alta amplifica esos efectos, y la medida ayuda a anticipar crisis fiscales.

Solo se leyó el resumen de la página, no el texto completo: la muestra, los coeficientes y las limitaciones se deben
leer en el documento antes de citarlos. Las cifras corresponden a 2025 y el FMI las actualiza en su
Monitor Fiscal; son `DINAMICO`.

## 4. Percentil 95 y brecha P95-P50

Imagina muchos resultados posibles de la deuda / PIB ordenados de menor a mayor.

- **P50 (mediana):** la mitad de los resultados queda por debajo.
- **P95:** 95 de cada 100 quedan por debajo. No es el peor caso: todavía hay 5 % más altos.
- **P95-P50:** distancia entre un resultado desfavorable y el central. Si crece, hay más riesgo al alza aunque la
  mediana no cambie.

Esta resta es una forma pedagógica de leer la distribución. Ejemplo resuelto con once resultados **inventados**
(58, 59, 60, 61, 62, 63, 64, 66, 69, 75 y 82 % del PIB): P50 = 63,0, P95 = 78,5 y P95-P50 = 15,5 puntos.

```bash
python scripts/herramientas_financieras.py percentiles 58 59 60 61 62 63 64 66 69 75 82
```

Esto no estima el Debt-at-Risk de ningún país: solo muestra qué significan los términos.

## 5. Cómo podría llegar a una empresa

```mermaid
flowchart TD
    D["Más riesgo de deuda pública"] -.-> S["Riesgo soberano percibido"]
    D -.-> F["Condiciones financieras"]
    S -.-> C["Costo de financiamiento y de capital"]
    F -.-> B["Disponibilidad de crédito y refinanciamiento"]
    F -.-> X["Tipo de cambio"]
    C --> E["Caja e inversión de tu empresa"]
    B --> E
    X --> E
    B -.-> P["Crédito comercial de clientes y proveedores"]
    P --> E
```

Las líneas punteadas son **hipótesis**: dependen del país, el momento, el banco y la empresa. Una variación de
Debt-at-Risk no produce automáticamente un alza determinada en la tasa de tu crédito.

| Mecanismo | Señal propia que lo confirmaría | Si no aparece |
|---|---|---|
| Costo de financiamiento | cotizaciones más caras en dos entidades | no supongas el alza |
| Restricción bancaria | menos monto, más garantías, línea no renovada | mantén el escenario en vigilancia |
| Liquidez | cobros que se atrasan, proveedores que acortan plazo | revisa de nuevo el mes siguiente |
| Tipo de cambio | costo de reposición mayor | mide solo la exposición |
| Costo de capital e inversión | proyectos que dejan de pagarse con la tasa nueva | no frenes por titulares |

## 6. Fórmulas

| Indicador | Fórmula | Condición |
|---|---|---|
| Tasa mensual equivalente | `i = (1 + a)^(1/12) − 1` | a es anual efectiva; no dividas por 12 |
| Cuota fija | `C = M·i / (1 − (1+i)^−n)` | i y n en meses |
| Cobertura de deuda | `DSCR = F / S` | F y S del mismo mes; sin deuda no existe |
| Flujo semanal | `mensual × 12 / 52` | reparto parejo: ajusta a tus fechas reales |
| Meses de supervivencia | `caja disponible / −flujo mensual` | solo si el flujo es negativo |

Las líneas de crédito **no comprometidas** no se cuentan como caja: en una crisis pueden no estar.

## 7. Escenarios ejecutables

El archivo [38_escenario_deuda_publica.json](../templates/38_escenario_deuda_publica.json) guarda fecha, moneda,
unidades y el supuesto escrito de cada escenario. Cópialo, cambia las cifras y ejecútalo:

```bash
python scripts/herramientas_financieras.py escenario templates/38_escenario_deuda_publica.json
python scripts/herramientas_financieras.py convertir-tasa --anual 0.18
```

Las [tres situaciones resueltas](../case-studies/25-deuda-publica-tres-situaciones.md) usan ese mismo archivo.

## 8. Gestión preventiva

| Práctica | Pregunta de control |
|---|---|
| Reserva de liquidez | ¿cuántos meses cubre sin ventas nuevas ni líneas no comprometidas? |
| Diversificar financistas | ¿qué pasa si el principal no renueva? |
| Controlar endeudamiento | ¿la cobertura resiste tasa y ventas peores? |
| Plan de contingencia | ¿quién hace qué cuando se cruza un umbral? |
| Flujo de 13 semanas | ¿en qué semana vence algo que no puedes pagar? |
| Compromisos contractuales | ¿hay covenants, aceleración o avisos de no renovación? |
| Continuidad operacional | ¿qué proceso se protege primero? |

## 9. Errores frecuentes

- Leer P95 como pronóstico o como el peor resultado posible.
- Convertir puntos de deuda / PIB en puntos de tasa de tu crédito.
- Sumar a la caja una línea no comprometida.
- Dividir la tasa anual por 12.
- Celebrar que la cuota baja cuando baja porque el banco renovó menos y hay que pagar capital.

## 10. Actividad y rúbrica

**Actividad.** Copia el archivo de escenarios con una empresa ficticia, define base, restrictivo y severo, ejecuta el
tablero y escribe una decisión. Clasifica cada afirmación como hecho, hipótesis o supuesto.

| Criterio | Insuficiente | Logrado |
|---|---|---|
| Cálculo | cifra no reproducible | unidades, fórmula y resultado correctos |
| Interpretación | repite el número | explica qué cambia para la empresa |
| Riesgos | lista genérica | riesgo, señal y umbral |
| Coherencia financiera | plazos o tasas mezclados | flujo, deuda y caja cuadran |
| Decisión | opinión | alternativas comparadas, responsable y fecha |
| Evidencia | todo suena a hecho | separa hecho, hipótesis y supuesto |

## 11. Límites

Debt-at-Risk trata de deuda pública de países, no de empresas ni de tasas privadas. Los escenarios son aritmética
sobre supuestos inventados; el flujo semanal reparte los montos en forma pareja y no modela impuestos, estacionalidad
ni comisiones. La [investigación sobre fragilidad bancaria y spread soberano](https://github.com/mauriciovalenzuela742/Financial-fragility-tail-risk-and-sovereign-spread-in-emerging-economies)
es una referencia distinta, con asociaciones y no efectos causales (ver la sección 8 de la guía anterior).

Para seguir un crédito que se renueva cada año, ve a la
[guía de renovación de créditos](25_RENOVACION_DE_CREDITOS.md).

## 12. Glosario

| Término | Definición operacional |
|---|---|
| Deuda pública | obligaciones del Estado, usualmente medidas sobre el PIB |
| Debt-at-Risk | cuantil alto de la distribución de la deuda pública futura |
| Percentil 95 | valor bajo el cual queda el 95 % de los resultados |
| Brecha P95-P50 | distancia entre el resultado desfavorable y la mediana |
| Condiciones financieras | costo y facilidad para obtener financiamiento |
| Riesgo de refinanciamiento | no poder reemplazar una deuda que vence, o hacerlo peor |
| Línea comprometida | crédito que la entidad está obligada a entregar bajo condiciones |

---

[← Inicio](../README.md) · [Riesgo macrofinanciero](23_RIESGO_MACROFINANCIERO.md) ·
[Tres situaciones](../case-studies/25-deuda-publica-tres-situaciones.md)
