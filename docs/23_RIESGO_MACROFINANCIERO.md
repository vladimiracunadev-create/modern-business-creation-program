# Riesgo macrofinanciero, resiliencia y financiamiento empresarial

> **En una frase:** la empresa no controla las tasas, el tipo de cambio ni el crédito, pero sí controla cuánto la
> dañan: midiendo su exposición, guardando liquidez y decidiendo antes de que se acaben las opciones.

Material educativo. No es un curso de banca, inversiones ni econometría, y no es asesoría financiera. Las tasas,
tipos de cambio, programas y condiciones son `DINAMICO`: se verifican en la fuente a la fecha de uso. Los ejemplos
son sintéticos (`GUIA-PRACTICA`). Fecha de consulta de fuentes: **2026-12-03**.

## 1. El camino de transmisión

```mermaid
flowchart TD
    ECO["Economía:<br/>ciclo, inflación, tipo de cambio,<br/>riesgo país"] --> FIN["Sistema financiero:<br/>costo y disponibilidad de crédito"]
    ECO --> DEM["Clientes y proveedores"]
    FIN --> CAJA["Caja de la empresa"]
    DEM --> CAJA
    CAJA --> DEC{"Invertir, endeudarse,<br/>conservar o ajustar"}
    DEC --> SEG["Indicadores y revisión"]
    SEG --> DEC
```

## 2. Conceptos, de inicial a profesional

| Concepto | Qué ocurre y por qué | Cómo llega a la empresa |
|---|---|---|
| Ciclo económico | la actividad alterna expansiones y desaceleraciones | ventas, morosidad y plazos |
| Inflación | sube el nivel general de precios | costos, reajustes, capital de trabajo mayor |
| Tipo de cambio | precio de la moneda extranjera | costo de importar, ingreso de exportar, deuda en divisa |
| Riesgo soberano | duda sobre la capacidad del Estado de pagar su deuda | encarece el financiamiento del país |
| Riesgo país | conjunto de riesgos de operar en un país: soberano, cambiario, político, institucional | costo de capital e inversión |
| Spread soberano | diferencia de rendimiento entre deuda del país y una referencia | señal de percepción de riesgo, no tasa de tu crédito |
| Vulnerabilidad bancaria | bancos con menos holgura para absorber pérdidas | menos crédito, más exigencias |
| Restricción crediticia | los prestamistas reducen montos o endurecen requisitos | líneas que no se renuevan |
| Riesgo extremo de crecimiento | cuán malo puede ser el crecimiento en un escenario adverso, no el promedio | escenario de estrés más severo |

**Nivel inicial:** saber cuántos meses de caja tienes. **Intermedio:** proyectar 13 semanas y escenarios.
**Profesional:** políticas de liquidez, cobertura y concentración con umbrales aprobados.

## 3. Fórmulas

| Indicador | Fórmula | Variables | Límite |
|---|---|---|---|
| Cuota fija | `C = M·i / (1 − (1+i)^−n)` | M monto, i tasa mensual, n meses | no incluye comisiones ni seguros |
| Cobertura de deuda | `DSCR = F / S` | F flujo disponible, S interés más capital del período | un promedio oculta meses malos |
| Endeudamiento | `D / (D + P)` | D deuda financiera, P patrimonio contable | el valor contable no es el de mercado |
| Costo promedio de capital | `WACC = D/(D+P)·kd·(1−t) + P/(D+P)·ke` | kd costo deuda, ke costo patrimonio, t impuesto | ke es una estimación |
| Tasa real | `r = (1+n)/(1+π) − 1` | n tasa nominal, π inflación del mismo período | π futura es supuesto |
| Capital de trabajo | `activo corriente − pasivo corriente` | saldos del balance | positivo no garantiza liquidez |
| Ciclo de caja | `días inventario + días por cobrar − días por pagar` | promedios | varía con la estacionalidad |
| Meses de caja | `caja / quema neta mensual` | quema = egresos − ingresos en efectivo | supone quema constante |
| Cobertura de obligaciones | `(caja + líneas disponibles) / obligaciones a 90 días` | líneas comprometidas | una línea no comprometida puede cerrarse |
| Concentración | `HHI = Σ sᵢ²` | sᵢ participación de cada financista | no mide la salud de cada uno |
| Margen importador | `venta − USD·tc − otros` | tc tipo de cambio | omite plazos y efecto en demanda |

## 4. Ejemplo resuelto

Un negocio debe $60.000.000 a 36 meses. Con tasa mensual 1,0 % paga $1.992.859; con 1,6 %, $2.205.433. Si genera
$2.600.000 disponibles, la cobertura baja de 1,30 a 1,18. La conclusión no es «no endeudarse», sino que el margen de
error se redujo y la renovación es un riesgo que debe vigilarse. Más ejemplos en los
[siete casos](../case-studies/24-riesgo-macrofinanciero-siete-casos.md).

```bash
python scripts/herramientas_financieras.py casos
python scripts/herramientas_financieras.py tasas --monto 60000000 --plazo 36 --tasas 0.010 0.016
```

## 5. Herramientas

| Necesidad | Herramienta |
|---|---|
| Capacidad de pago | `herramientas_financieras.py capacidad` |
| Flujo de caja | `herramientas_financieras.py flujo` y [flujo de 13 semanas](../templates/07_cashflow_13_weeks.csv) |
| Sensibilidad a tasas | `herramientas_financieras.py tasas` |
| Riesgo cambiario | `herramientas_financieras.py cambiario` |
| Estrés de liquidez | `herramientas_financieras.py estres` |
| Concentración | `herramientas_financieras.py concentracion` |
| Matriz de riesgo financiero | [plantilla 35](../templates/35_matriz_riesgo_financiero.csv) |
| Escenarios de financiamiento | [plantilla 34](../templates/34_escenarios_financiamiento.csv) |
| Plan de continuidad financiera | [plantilla 36](../templates/36_plan_continuidad_financiera.md) |
| Tablero de indicadores | [plantilla 37](../templates/37_tablero_macrofinanciero.csv) |

## 6. Decisiones de dirección

| Decisión | Pregunta antes de decidir | Riesgo de la alternativa |
|---|---|---|
| Invertir | ¿se paga en el escenario de estrés? | capital inmovilizado |
| Expandir | ¿qué gatillo detiene el avance? | costos fijos difíciles de revertir |
| Endeudarse | ¿la cobertura resiste una tasa y ventas peores? | pago obligatorio sin flujo |
| Diversificar | ¿reduce de verdad una dependencia? | complejidad y costo |
| Conservar liquidez | ¿qué oportunidad se pierde? | rezago competitivo |
| Reducir exposición | ¿qué cuesta la cobertura o el ajuste? | pagar por algo que no ocurre |

## 7. El método en diez preguntas

1. ¿Qué ocurre?
2. ¿Por qué ocurre?
3. ¿Cómo afecta a la empresa?
4. ¿Qué indicadores lo muestran?
5. ¿Cómo se calculan las consecuencias?
6. ¿Qué alternativas hay?
7. ¿Qué riesgo trae cada una?
8. ¿Qué información falta?
9. ¿Cómo se documenta la decisión?
10. ¿Cómo y cuándo se evalúa el resultado?

## 8. Qué enseña la investigación de referencia y qué no

Se estudió el repositorio de una tesis de magíster en economía aplicada (Universidad de Chile) sobre
[fragilidad bancaria, riesgo de cola del crecimiento y spread soberano](https://github.com/mauriciovalenzuela742/Financial-fragility-tail-risk-and-sovereign-spread-in-emerging-economies)
en economías emergentes. Se leyó su README (nota de estado del 2026-10-28), no el texto completo de la tesis.
Según ese resumen, con una muestra de 13 economías y datos trimestrales de 2004 a 2026:

- la fragilidad bancaria y el riesgo de una caída severa del crecimiento coincidieron más de lo esperado por azar;
- **no** halló evidencia de que juntos amplifiquen el spread más que la suma, aunque no puede descartar una
  amplificación pequeña;
- el riesgo de cola del crecimiento agregó poco a la explicación del spread;
- el propio autor describe los resultados como asociaciones, no como efectos causales.

**Lección empresarial** (interpretación pedagógica de este programa, no conclusión de la tesis): conviene estresar
juntos el golpe de demanda y la restricción de crédito, porque pueden llegar a la vez, sin asumir que el daño se
multiplica ni que el spread soberano predice la tasa de tu crédito. La tesis estudia países, no empresas.

El concepto de mirar la cola de la distribución del crecimiento se apoya en Adrian, Boyarchenko y Giannone (2019),
[Vulnerable Growth](https://doi.org/10.1257/aer.20161923), y en el capítulo del FMI de octubre de 2017 citado abajo.

## 9. Contexto chileno y fuentes

| Fuente | Para qué sirve |
|---|---|
| [Banco Central de Chile](https://www.bcentral.cl/) | series de tasas, tipo de cambio, UF e inflación |
| [CMF: publicación de la tasa máxima convencional](https://www.cmfchile.cl/portal/estadisticas/626/w4-propertyvalue-46544.html) | calendario de publicación; el valor se lee en el Diario Oficial |
| [Hacienda: deuda pública](https://www.hacienda.cl/areas-de-trabajo/finanzas-internacionales/oficina-de-la-deuda-publica) | deuda soberana y clasificaciones |
| [CORFO: financiamiento MiPymes](https://www.corfo.gob.cl/sites/cpp/financiamiento-mipymes/) | créditos y coberturas vigentes |
| [FMI: Global Financial Stability Report](https://www.imf.org/en/publications/gfsr) | riesgos financieros globales |
| [FMI: Is Growth at Risk?](https://www.imf.org/en/publications/gfsr/issues/2019/10/11/global-financial-stability-report-october-2017-is-growth-at-risk-45056) | condiciones financieras y distribución del crecimiento |
| [Banco Mundial: Finance and Prosperity 2026](https://www.worldbank.org/en/publication/finance-and-prosperity-2026) | resiliencia financiera y financiamiento a MiPymes |

Este documento no publica tasas, plazos ni requisitos vigentes: se consultan y se fechan al usarlos.

## 10. Errores frecuentes

- Confundir utilidad con capacidad de pago.
- Comparar créditos por la cuota y no por el costo total.
- Contar como liquidez una línea que el banco puede cerrar.
- Estresar una variable a la vez cuando suelen moverse juntas.
- Leer una asociación estadística como causa o como pronóstico.
- Esperar a atrasarse para conversar con acreedores.

## 11. Actividad y evaluación

Con una empresa ficticia: arma balance y flujo simplificados; calcula cobertura, meses de caja y HHI; define tres
escenarios; elige una decisión y regístrala en la plantilla 36.

Preguntas: ¿qué variable externa daña primero tu caja? ¿Con qué número cambiarías de decisión? ¿Qué dato te falta y
quién lo tiene?

**Criterios de aceptación**

- [ ] cada cifra tiene fórmula, supuesto, fuente o la marca «ficticio»;
- [ ] hay un escenario que combina caída de ventas y restricción de crédito;
- [ ] se comparan al menos tres alternativas con sus riesgos;
- [ ] la decisión tiene responsable, umbral y fecha de revisión;
- [ ] ninguna simulación se presenta como predicción.

Para deuda pública y escenarios de refinanciamiento sigue en la
[guía de Debt-at-Risk](24_DEUDA_PUBLICA_DEBT_AT_RISK.md).

## 12. Glosario

| Término | Definición operacional |
|---|---|
| Liquidez | capacidad de pagar a tiempo con caja o recursos disponibles |
| Solvencia | capacidad de los activos y flujos para responder por las deudas |
| Cobertura cambiaria | contrato o práctica que reduce la sensibilidad al tipo de cambio |
| Covenant | condición del crédito cuyo incumplimiento puede acelerar la deuda |
| Prueba de estrés | cálculo de qué pasa bajo un supuesto adverso declarado |
| Estructura de capital | mezcla de deuda y patrimonio que financia la empresa |
| Refinanciamiento | reemplazar deuda que vence por deuda nueva |

---

[← Inicio](../README.md) · [Financiamiento](10_FINANCING_AND_STATE_SUPPORT.md) ·
[Compliance y riesgo](13_COMPLIANCE_RISK.md) · [Crisis](14_CRISIS_INSOLVENCY_CLOSURE.md)
