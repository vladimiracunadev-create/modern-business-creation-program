# Clase 124 — Escenarios base, estrés y supervivencia

> **Parte 09 · Finanzas, caja, precios y economía unitaria** — clase 12 de 14

**Estado de evidencia:** `GUIA-PRACTICA` · **Jurisdicción:** Chile-first · **Fecha base normativa:** 07-08-2026<br>
**Decisión que habilita:** definir escenarios, gatillos y palancas después de probar la sostenibilidad económica y de liquidez<br>
**Entregable:** proyección conservadora, base y expansiva, más estrés o supervivencia cuando aplique, con procedencia y fórmula de cada cifra

## 🎯 Propósito

Construir escenarios conservador, base y expansivo que conecten operación, costos, caja y capital, añadiendo estrés cuando aplique.

## 📚 Resultados de aprendizaje

Al finalizar esta clase podrás:

1. **Definir** con precisión los cuatro conceptos de la tabla siguiente y usarlos para describir un caso real.
2. **Explicar** por qué esta materia condiciona decisiones de otras partes del programa.
3. **Decidir** —definir escenarios, gatillos y palancas después de probar la sostenibilidad económica y de liquidez— y justificar la decisión por escrito.
4. **Producir** el entregable de la clase y contrastarlo contra su criterio de aceptación.
5. **Distinguir** el dato estable del dato dinámico que exige revalidación en la fuente oficial.

## 🧩 Conceptos centrales

| Concepto | Comprensión verificable |
|---|---|
| **Escenario base** | Proyección con supuestos más probables. |
| **Escenario de estrés** | Proyección con supuestos adversos pero plausibles. |
| **Escenario de supervivencia** | Mínimo con el que la empresa sigue existiendo. |
| **Prueba de sostenibilidad** | Contraste entre la promesa del producto y las fuentes reales de caja y rendimiento. |

## 🗺️ Modelo mental: Cuánta caja queda a fin de año según el escenario

> **La idea en una frase:** Toda empresa construye al menos escenarios conservador, base y expansivo; cuando la liquidez o una promesa de rendimiento lo exigen, añade estrés y supervivencia, y cada uno reconcilia volumen, precio, costos y caja.

![Esquema: Cuánta caja queda a fin de año según el escenario](modelo-mental.svg)

**Qué mirar primero:** Cada barra es una proyección de caja. Importa menos acertar el escenario que saber qué harás si ocurre el de estrés: con qué señales y con qué palancas.

**Una analogía:** Es la planificación de una expedición: no sabes qué clima habrá, pero llevas carpa para el viento, comida para un día de más y un plan si el camino se cierra.

## 📖 Desarrollo

### 1. El fondo del asunto

Toda empresa construye como mínimo escenarios conservador, base y expansivo; cuando la liquidez o una promesa de rendimiento lo exigen, añade estrés y supervivencia. Cada escenario reconcilia volumen, precio, ventas, ingresos, costos variables, costos fijos, margen, inversión inicial, CAPEX, OPEX, capital de trabajo, caja, break-even, runway y necesidad de capital. Cada cifra se marca como dato histórico, supuesto o cálculo derivado. En productos financieros, Celsius y Terra muestran además por qué deben estresarse simultáneamente retiros, activos y confianza, sin trasladar sentencias extranjeras como reglas chilenas.

### 2. Cómo se traduce en la práctica

Define las variables de cada escenario (volumen, precio, costos, plazos de cobro) y asegúrate de que reconcilien con tu caja. Fija gatillos observables y la respuesta asociada. Si ofreces un rendimiento o una promesa a terceros, prueba que se sostiene en el escenario de estrés: los casos de Celsius y Terra muestran lo que ocurre cuando no se prueba.

### 3. Marco aplicable y quién interviene

- economía unitaria: CAC, LTV, payback, MRR, ARR, churn y NRR
- ciclo de conversión de efectivo y capital de trabajo
- costo de capital y evaluación de deuda

**Autoridades o contrapartes involucradas:** Banco Central de Chile, CMF, SII.
**Profesionales de apoyo:** CFO o controller, contador, asesor financiero. La participación concreta depende del riesgo, del
tamaño de la empresa y de la actividad económica.

### 4. Pruébalo tú: mini simulación

Construye cuatro escenarios para tu empresa. Para el estrés, supón que tus ventas caen 30 % por tres meses y que un cliente grande paga con 60 días de retraso. Calcula la caja mínima que alcanzarías y en qué semana cruzas tu piso. Define el gatillo (por ejemplo, ventas bajo cierto nivel dos semanas seguidas) y tres palancas: recorte de gastos, renegociar pagos y línea de crédito. Los números son ilustrativos; usa los tuyos.

### 5. En qué se apoya

- **Celsius: declaración de culpabilidad y sentencia del fundador** (Departamento de Justicia de Estados Unidos): El Departamento de Justicia de EE. UU. informa la condena del fundador de Celsius, plataforma que ofrecía rendimientos y colapsó cuando no pudo sostener sus compromisos.
- **Terraform, UST y LUNA: declaración de culpabilidad y sentencia de Do Kwon** (Departamento de Justicia de Estados Unidos): El Departamento de Justicia de EE. UU. informa la condena del fundador de Terraform, cuyo ecosistema colapsó, ejemplo de lo que ocurre cuando un modelo no resiste un escenario adverso.

*Las lecturas de apoyo ofrecen marcos conceptuales; lo que exige la ley chilena se verifica en las fuentes oficiales de esta clase.*

## 🌐 Entorno macrofinanciero: pruebas de estrés de liquidez con varios golpes a la vez

[Guía de riesgo macrofinanciero](../../../docs/23_RIESGO_MACROFINANCIERO.md#8-qué-enseña-la-investigación-de-referencia-y-qué-no) · estado `GUIA-PRACTICA`; tasas,
tipos de cambio y programas son `DINAMICO`.

- **Qué ocurre:** Los problemas rara vez llegan solos: cae la venta, sube el costo y el crédito se cierra en el mismo período.
- **Por qué ocurre:** Comparten causas, como una desaceleración que afecta a la vez a clientes, proveedores y prestamistas.
- **Cómo afecta a la empresa:** Un plan que resiste cada golpe por separado puede fallar cuando se combinan.

| Indicador | Cálculo | Variables y condiciones |
|---|---|---|
| Flujo estresado | `F = V(1−c)·(1 − v·(1+a)) − fijos − deuda` | c caída, a alza de costo, v costo variable |
| Meses de caja | `m = caja / (−F)` | solo si F es negativo |

**Ejemplo con cifras ficticias:** Ventas de $40.000.000, costo variable 55 %, fijos $15.000.000 y deuda $2.500.000: el flujo base es $500.000; con ventas 25 % menores es −$4.000.000 y $18.000.000 duran 4,5 meses.

| Alternativa | Riesgo que introduce |
|---|---|
| Reserva de liquidez | Rinde poco |
| Costos variables en vez de fijos | Puede subir el costo unitario |
| Plan de recorte por etapas | Aplicarlo tarde |

- **Información que falta para decidir:** Cuánto dura el golpe, qué costos son realmente reducibles y en cuántas semanas.
- **Cómo documentar la decisión:** Supuestos de cada escenario, resultado, medidas y gatillos.
- **Cómo evaluar el resultado:** Comparar el resultado real con el escenario que más se le parezca y corregir supuestos.

| Nivel | Qué se espera |
|---|---|
| **Inicial** | Calcula cuántos meses vives sin vender. |
| **Intermedio** | Combina caída de ventas, alza de costo y cuota mayor. |
| **Profesional** | Añade estrés inverso: qué combinación agota la caja antes del plazo tolerable. |

**Actividad:** Usa la herramienta de estrés y encuentra la caída de ventas que deja tu caja en menos de seis meses.

**Caso sintético:** [caso 4 de riesgo macrofinanciero](../../../case-studies/24-riesgo-macrofinanciero-siete-casos.md#caso-4-pyme-con-caída-de-ingresos-y-presión-de-caja).
Rehaz el estrés combinando dos golpes.

**Plantilla:** [Plan de continuidad financiera](../../../templates/36_plan_continuidad_financiera.md)

- **Prueba de estrés:** cálculo de resultados bajo supuestos adversos declarados.
- **Estrés inverso:** búsqueda del golpe que rompe la empresa.

*Las simulaciones no son predicciones ni recomendaciones universales.*

## 🏛️ Deuda pública y Debt-at-Risk

El escenario severo debe combinar ventas, costo y disponibilidad de crédito, sin contar líneas no comprometidas.

**Actividad:** Compara meses de supervivencia de expandir y conservar y fija el mínimo aceptable antes de mirar el resultado.

[Guía](../../../docs/24_DEUDA_PUBLICA_DEBT_AT_RISK.md) ·
[situación C](../../../case-studies/25-deuda-publica-tres-situaciones.md#situación-c-expandir-con-deuda-o-conservar-liquidez).
Los escenarios son ficticios: una variación de la deuda pública no fija la tasa de tu crédito.

## 🔁 Renovación de créditos

Los escenarios combinan tasa, renovación, ventas y costos durante varios años.

- **Fórmula:** `Caja final = caja + flujo − servicio + activos + aporte`
- **Ejercicio:** Ejecuta los escenarios parcial, ventas y cliente y ordena cuál deja antes sin caja.
- **Error frecuente:** Declarar insolvencia sin comparar activos, deudas y alternativas.

[Guía](../../../docs/25_RENOVACION_DE_CREDITOS.md) ·
[caso resuelto](../../../case-studies/26-renovacion-anual-de-credito.md) ·
[rúbrica](../../../docs/25_RENOVACION_DE_CREDITOS.md#9-ejercicios-y-rúbrica). Cifras ficticias; toda
respuesta se justifica con números.

## 🧪 Taller guiado

Aplica esta clase a **una** de las siguientes líneas de negocio y repite después el ejercicio con
una segunda línea de carga regulatoria distinta:

| Línea | Carga regulatoria |
|---|---|
| SaaS B2B con IA | media |
| Servicios profesionales | baja |
| E-commerce D2C | media |
| Alimentos o foodtech | alta |
| Exportación de servicios | media |
| Fintech regulada | alta |
| Construcción o servicios técnicos | alta |

**Secuencia de trabajo:**

1. Delimita el contexto: actividad económica, escala, comuna y etapa de la empresa.
2. Reúne los antecedentes que la decisión exige y anota la fecha de cada fuente.
3. Identifica las alternativas reales, incluida la de no hacer nada.
4. Evalúa el impacto en mercado, caja, personas, regulación y operación.
5. Toma la decisión y regístrala con sus supuestos.
6. Produce el entregable.
7. Contrástalo contra el criterio de aceptación.
8. Anota lo que requiere validación profesional y programa su revisión.

### 📦 Entregable

Proyección conservadora, base y expansiva, más estrés o supervivencia cuando aplique, con procedencia y fórmula de cada cifra.

Debe incluir decisión, supuestos, fuentes con fecha de consulta, responsable, riesgos
identificados y próximos pasos.

## 🏆 Reto verificable

Resuelve la misma materia para una segunda línea de negocio con distinta carga regulatoria y
explica por escrito **qué cambió, por qué y qué fuente lo determina**.

## ✅ Criterio de aceptación

- [ ] los tres escenarios reconcilian operación, costos, inversión, caja y capital requerido
- [ ] cada cifra se clasifica como histórica, supuesto o derivada y conserva fuente o fórmula
- [ ] los gatillos y palancas son ejecutables y tienen responsable
- [ ] cada afirmación regulatoria está referida a una fuente oficial con fecha de consulta;
- [ ] los datos dinámicos quedan marcados para revalidación;
- [ ] hay un responsable asignado y evidencia reproducible del trabajo.

## ⚠️ Errores frecuentes

**Propios de esta clase:**

- Cambiar solo ventas entre escenarios y dejar costos, capacidad y capital de trabajo iguales.
- Presentar un cálculo derivado como dato histórico o un supuesto como hecho.

**Característicos de la parte 09:**

- Proyectar ventas sin proyectar el desfase de cobro.
- Fijar precio sobre costo sin considerar el valor percibido ni el mercado.

## 🇨🇱 Checklist Chile

- [ ] ¿existe norma o autoridad específica para esta materia?
- [ ] ¿la fuente consultada está vigente a la fecha de ejecución?
- [ ] ¿se activa algún trámite ante el SII?
- [ ] ¿se activa algún requisito municipal o sectorial?
- [ ] ¿afecta a consumidores o al tratamiento de datos personales?
- [ ] ¿afecta a trabajadores o a la seguridad y salud en el trabajo?
- [ ] ¿afecta a impuestos, contabilidad o caja?
- [ ] ¿afecta a contratos o a propiedad intelectual?
- [ ] ¿requiere renovación, reporte periódico o revalidación?

## ❓ Preguntas de comprobación

1. ¿Qué cifras son históricas, cuáles supuestos y cuáles cálculos derivados?
2. ¿Cómo cambian capacidad, capital de trabajo, caja y capital requerido entre los tres escenarios?
3. ¿Qué gatillo activa una palanca concreta y quién es responsable?

## 🔗 Fuentes oficiales

**Departamento de Justicia de Estados Unidos — Celsius: declaración de culpabilidad y sentencia del fundador**  
<https://www.justice.gov/usao-sdny/pr/founder-celsius-sentenced-12-years-fraud-and-market-manipulation> · verificado 2026-11-05

- *Qué contiene:* Registra que Alexander Mashinsky se declaró culpable en diciembre de 2024 y fue sentenciado en mayo de 2025, y describe hallazgos sobre sostenibilidad de rendimientos, liquidez, uso de depósitos y comunicación de riesgos.
- *Cómo leerla:* Distingue los hechos reconocidos en la declaración de culpabilidad y considerados en la sentencia de las reglas aplicables a una empresa chilena. El aprendizaje empresarial es probar la fuente del rendimiento, el calce de liquidez y la evidencia detrás de cada comunicación.
- *Uso en esta clase:* aporta el marco de «Celsius: declaración de culpabilidad y sentencia del fundador» para definir escenarios, gatillos y palancas después de probar la sostenibilidad económica y de liquidez.

**Departamento de Justicia de Estados Unidos — Terraform, UST y LUNA: declaración de culpabilidad y sentencia de Do Kwon**  
<https://www.justice.gov/usao-sdny/pr/crypto-enabled-fraudster-sentenced-orchestrating-40-billion-fraud> · verificado 2026-11-05

- *Qué contiene:* Registra la declaración de culpabilidad de agosto de 2025 y la sentencia de diciembre de 2025, y describe hechos sobre el funcionamiento comunicado de UST, intervenciones no reveladas y respuesta posterior a la pérdida de estabilidad.
- *Cómo leerla:* Úsala para someter a estrés el mecanismo del producto, sus dependencias, incentivos, liquidez y comunicación. La sentencia estadounidense acredita conducta en ese proceso; no crea por sí sola una regla jurídica aplicable en Chile.
- *Uso en esta clase:* aporta el marco de «Terraform, UST y LUNA: declaración de culpabilidad y sentencia de Do Kwon» para definir escenarios, gatillos y palancas después de probar la sostenibilidad económica y de liquidez.

**Fondo Monetario Internacional — Global Financial Stability Report, octubre 2017: Is Growth at Risk?**  
<https://www.imf.org/en/publications/gfsr/issues/2019/10/11/global-financial-stability-report-october-2017-is-growth-at-risk-45056> · verificado 2026-12-03

- *Qué contiene:* Relaciona las condiciones financieras con la distribución del crecimiento futuro del producto, incluidos sus resultados adversos.
- *Cómo leerla:* Quédate con la idea de mirar escenarios adversos y no solo el promedio; su alcance es de países y no de una empresa en particular.
- *Uso en esta clase:* aporta el marco de «Global Financial Stability Report, octubre 2017: Is Growth at Risk?» para definir escenarios, gatillos y palancas después de probar la sostenibilidad económica y de liquidez.

**Repositorio académico en GitHub — Fragilidad bancaria, riesgo de cola del crecimiento y spread soberano en economías emergentes (repositorio de tesis)**  
<https://github.com/mauriciovalenzuela742/Financial-fragility-tail-risk-and-sovereign-spread-in-emerging-economies> · verificado 2026-12-03

- *Qué contiene:* README de una tesis de magíster con datos de 13 economías emergentes; reporta asociaciones entre fragilidad bancaria, riesgo de cola y spread.
- *Cómo leerla:* Es investigación sobre países y no causal; lee sus limitaciones antes de citar una cifra.
- *Uso en esta clase:* aporta el marco de «Fragilidad bancaria, riesgo de cola del crecimiento y spread soberano en economías emergentes (repositorio de tesis)» para definir escenarios, gatillos y palancas después de probar la sostenibilidad económica y de liquidez.

**Fondo Monetario Internacional — Debt-at-Risk (IMF Working Paper 2025/086)**  
<https://doi.org/10.5089/9798229010122.001> · verificado 2026-12-03

- *Qué contiene:* Marco de regresión de cuantiles sobre la distribución de la deuda pública futura de países y su cola de riesgo.
- *Cómo leerla:* Aquí se leyó solo el resumen oficial; revisa muestra, método y límites en el texto antes de citar cifras.
- *Uso en esta clase:* aporta el marco de «Debt-at-Risk (IMF Working Paper 2025/086)» para definir escenarios, gatillos y palancas después de probar la sostenibilidad económica y de liquidez.

Complementos del repositorio: [glosario](../../../docs/19_GLOSSARY.md) ·
[ruta de lecturas](../../../docs/15_BOOKS_AND_LEARNING_PATH.md) ·
[catálogo de fuentes](../../../docs/16_OFFICIAL_SOURCE_CATALOG.md).

> [!IMPORTANT]
> Material educativo. Para una decisión real de alto impacto hay que verificar la fuente oficial
> vigente y validar con el profesional competente.

---

| Anterior | Índice | Siguiente |
|---|---|---|
| [← 123 · Deuda buena, deuda mala y costo de capital](../class-11-deuda-buena-deuda-mala-y-costo-de-capital/README.md) | [Parte 09](../README.md) · [Programa](../../../README.md) | [125 · Dashboard financiero del fundador →](../class-13-dashboard-financiero-del-fundador/README.md) |
