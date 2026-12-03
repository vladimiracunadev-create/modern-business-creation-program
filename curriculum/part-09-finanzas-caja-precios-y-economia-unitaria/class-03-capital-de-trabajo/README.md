# Clase 115 — Capital de trabajo

> **Parte 09 · Finanzas, caja, precios y economía unitaria** — clase 3 de 14

**Estado de evidencia:** `GUIA-PRACTICA` · **Jurisdicción:** Chile-first · **Fecha base normativa:** 07-08-2026<br>
**Decisión que habilita:** determinar cuánta caja libera cada mejora en inventario, cobro o pago<br>
**Entregable:** cálculo de capital de trabajo con sensibilidad a cambios en días de inventario, cobro y pago

## 🎯 Propósito

Calcular cuánta caja libera cada mejora en inventario, cobro o pago, porque suele ser la fuente de financiamiento más rápida y barata disponible.

## 📚 Resultados de aprendizaje

Al finalizar esta clase podrás:

1. **Definir** con precisión los cuatro conceptos de la tabla siguiente y usarlos para describir un caso real.
2. **Explicar** por qué esta materia condiciona decisiones de otras partes del programa.
3. **Decidir** —determinar cuánta caja libera cada mejora en inventario, cobro o pago— y justificar la decisión por escrito.
4. **Producir** el entregable de la clase y contrastarlo contra su criterio de aceptación.
5. **Distinguir** el dato estable del dato dinámico que exige revalidación en la fuente oficial.

## 🧩 Conceptos centrales

| Concepto | Comprensión verificable |
|---|---|
| **Capital de trabajo** | Recursos que la operación inmoviliza permanentemente. |
| **Días de inventario** | Tiempo promedio que el inventario permanece antes de venderse. |
| **Días de cobro** | Plazo promedio efectivo de cobranza. |
| **Días de pago** | Plazo promedio de pago a proveedores. |

## 🗺️ Modelo mental: El dinero da una vuelta antes de volver

> **La idea en una frase:** El capital de trabajo requerido crece proporcionalmente a las ventas, por eso crecer consume caja; reducirlo actuando sobre inventario, cobro y pago libera dinero sin financiamiento externo.

![Esquema: El dinero da una vuelta antes de volver](modelo-mental.svg)

**Qué mirar primero:** El ciclo muestra la vuelta que da el dinero. Cada paso tarda días; mientras más largo el ciclo, más caja debes tener para sostenerlo. Acortarlo es como fabricar caja.

**Una imagen cotidiana:** Es un tobogán de agua con bombeo: el agua sube, baja y vuelve; si baja lento, necesitas más agua para mantenerlo funcionando.

## 📖 Desarrollo

### 1. El fondo del asunto

El capital de trabajo requerido crece proporcionalmente a las ventas: por eso el crecimiento consume caja. Reducirlo actuando sobre inventario, cobro y pago libera dinero sin necesidad de financiamiento externo, y suele ser la palanca más rápida disponible.

### 2. Cómo se traduce en la práctica

Mide tus tres días: de inventario, de cobro y de pago, y calcula el ciclo y el capital de trabajo. Para cada mejora de un día, estima cuánto dinero libera. Prioriza las palancas más fáciles: acordar pagos más largos, incentivar cobros anticipados o reducir inventarios lentos. Antes de crecer, calcula cuánto capital de trabajo necesitará el nuevo volumen.

### 3. Marco aplicable y quién interviene

- economía unitaria: CAC, LTV, payback, MRR, ARR, churn y NRR
- ciclo de conversión de efectivo y capital de trabajo
- costo de capital y evaluación de deuda

**Autoridades o contrapartes involucradas:** Banco Central de Chile, CMF, SII.
**Profesionales de apoyo:** CFO o controller, contador, asesor financiero. La participación concreta depende del riesgo, del
tamaño de la empresa y de la actividad económica.

### 4. Antes y después

Antes: una distribuidora mantiene inventario por 60 días, cobra a 45 y paga a 30. Su ciclo es de 75 días: por cada millón de venta mensual necesita financiar gran parte del costo durante dos meses y medio. Después: negocia pagar a 45 días, baja el inventario a 40 días y consigue cobrar a 35. El ciclo se acorta a 30 días y se liberan decenas de millones de caja sin pedir un crédito (caso ilustrativo).

### 5. En qué se apoya

- **Financial Intelligence** (Harvard Business Review Press): Berman y Knight explican el capital de trabajo y el efecto de los días de cobro, pago e inventario sobre la caja.
- **Principles of Corporate Finance** (McGraw-Hill): Brealey y Myers tratan la administración del capital de trabajo como parte de las decisiones financieras de corto plazo.

*Las lecturas de apoyo ofrecen marcos conceptuales; lo que exige la ley chilena se verifica en las fuentes oficiales de esta clase.*

## 🌐 Entorno macrofinanciero: capital de trabajo cuando suben precios o plazos de cobro

[Guía de riesgo macrofinanciero](../../../docs/23_RIESGO_MACROFINANCIERO.md#3-fórmulas) · estado `GUIA-PRACTICA`; tasas,
tipos de cambio y programas son `DINAMICO`.

- **Qué ocurre:** La misma operación pasa a necesitar más dinero: suben los costos de reposición y los clientes pagan más lento.
- **Por qué ocurre:** La inflación encarece inventarios y la menor liquidez del entorno alarga los pagos en la cadena.
- **Cómo afecta a la empresa:** Se vende lo mismo o más y aun así falta caja, que termina financiándose con deuda más cara.

| Indicador | Cálculo | Variables y condiciones |
|---|---|---|
| Ciclo de caja | `CCC = DI + DC − DP` | días de inventario, por cobrar y por pagar |
| Necesidad financiada | `N ≈ ventas diarias × CCC` | aproximación con ventas como base |

**Ejemplo con cifras ficticias:** Con ventas diarias de $1.300.000, subir el ciclo de 40 a 55 días pide cerca de $19.500.000 adicionales.

| Alternativa | Riesgo que introduce |
|---|---|
| Cobrar antes o con anticipo | Puede afectar la relación comercial |
| Reducir inventario lento | Riesgo de quiebre de stock |
| Factoring | Su costo erosiona el margen si se usa siempre |

- **Información que falta para decidir:** Antigüedad de la cartera, rotación por producto y plazos realmente cumplidos.
- **Cómo documentar la decisión:** Cálculo del ciclo antes y después, supuestos y fuente de financiamiento de la diferencia.
- **Cómo evaluar el resultado:** Comparar mensualmente el ciclo real con el proyectado y el costo financiero asumido.

| Nivel | Qué se espera |
|---|---|
| **Inicial** | Compara cuándo pagas con cuándo cobras en tus últimas diez ventas. |
| **Intermedio** | Calcula el ciclo cada mes y simula quince días más de cobro. |
| **Profesional** | Gestiona el ciclo por segmento, cliente y proveedor con política de crédito aprobada. |

**Actividad:** Calcula tu necesidad de capital de trabajo si los costos suben 10 % y el cobro se atrasa 15 días.

**Caso sintético:** [caso 4 de riesgo macrofinanciero](../../../case-studies/24-riesgo-macrofinanciero-siete-casos.md#caso-4-pyme-con-caída-de-ingresos-y-presión-de-caja).
Mira cuánto capital queda atrapado en cuentas por cobrar e inventario.

**Plantilla:** [Tablero macrofinanciero](../../../templates/37_tablero_macrofinanciero.csv)

- **Ciclo de caja:** días entre pagar a proveedores y cobrar a clientes.
- **Inflación:** alza sostenida del nivel general de precios.

*Las simulaciones no son predicciones ni recomendaciones universales.*

## 🔁 Renovación de créditos

El capital de trabajo financiado con crédito anual depende de que lo renueven.

- **Fórmula:** `Interés = principal × tasa`
- **Ejercicio:** Con 1.000.000 y tasa que pasa de 6 % a 10 %, calcula el interés adicional y compáralo con el flujo de 90.000.
- **Error frecuente:** Financiar un déficit permanente como si fuera estacional.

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

Cálculo de capital de trabajo con sensibilidad a cambios en días de inventario, cobro y pago.

Debe incluir decisión, supuestos, fuentes con fecha de consulta, responsable, riesgos
identificados y próximos pasos.

## 🏆 Reto verificable

Resuelve la misma materia para una segunda línea de negocio con distinta carga regulatoria y
explica por escrito **qué cambió, por qué y qué fuente lo determina**.

## ✅ Criterio de aceptación

- [ ] la sensibilidad muestra caja liberada por cada palanca
- [ ] el capital de trabajo proyectado acompaña el plan de ventas
- [ ] cada afirmación regulatoria está referida a una fuente oficial con fecha de consulta;
- [ ] los datos dinámicos quedan marcados para revalidación;
- [ ] hay un responsable asignado y evidencia reproducible del trabajo.

## ⚠️ Errores frecuentes

**Propios de esta clase:**

- Financiar capital de trabajo estructural con deuda de corto plazo renovada indefinidamente.
- Alargar el pago a proveedores hasta dañar el suministro.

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

1. ¿Cuánta caja liberarías reduciendo cinco días tu plazo de cobro?
2. ¿Qué días de inventario tienes y cuánto dinero representan?
3. ¿Estás alargando el pago a proveedores hasta un punto que ya te encarece la compra?

## 🔗 Fuentes oficiales

**Biblioteca del Congreso Nacional · LeyChile — Normativa oficial consolidada**  
<https://www.bcn.cl/leychile/> · verificado 2026-11-05

- *Qué contiene:* Publica el texto oficial y consolidado de leyes, decretos y reglamentos, con la versión vigente a una fecha, el historial de modificaciones y la tramitación que las originó.
- *Cómo leerla:* Usa siempre el selector de versión vigente a la fecha en que ejecutarás el trámite, no la última publicada. Y lee el artículo transitorio: en normas en implantación gradual —jornada, datos personales— ahí está la fecha que realmente te aplica.
- *Uso en esta clase:* aporta el marco de «Normativa oficial consolidada» para determinar cuánta caja libera cada mejora en inventario, cobro o pago.

**Servicio de Impuestos Internos — Nuevos contribuyentes, inicio de actividades y DTE**  
<https://www.sii.cl/ayudas/nuevos_contribuyentes/boleta-vys-facturador.html> · verificado 2026-11-05

- *Qué contiene:* Reúne el circuito completo del contribuyente nuevo: obtención de RUT, declaración de inicio de actividades, elección de códigos de actividad económica y habilitación para emitir documentos tributarios electrónicos.
- *Cómo leerla:* Sepáralo en dos actos distintos que la página trata seguidos: el RUT identifica, el inicio de actividades habilita. Lo que te bloquea para facturar casi siempre está en el segundo, no en el primero.
- *Uso en esta clase:* aporta el marco de «Nuevos contribuyentes, inicio de actividades y DTE» para determinar cuánta caja libera cada mejora en inventario, cobro o pago.

**Corporación de Fomento de la Producción — Innovación, inversión y garantías**  
<https://www.corfo.cl/> · verificado 2026-11-05

- *Qué contiene:* Reúne los instrumentos de fomento a la innovación y la inversión, incluidos programas de capital semilla, escalamiento, garantías y cobertura de riesgo para el sistema financiero.
- *Cómo leerla:* Filtra por etapa de la empresa antes que por monto. Y verifica el componente de innovación que exige cada instrumento: presentar una expansión comercial como innovación es la causa más común de rechazo.
- *Uso en esta clase:* aporta el marco de «Innovación, inversión y garantías» para determinar cuánta caja libera cada mejora en inventario, cobro o pago.

**Banco Central de Chile — Estadísticas macroeconómicas, tipo de cambio y UF**  
<https://www.bcentral.cl/> · verificado 2026-11-05

- *Qué contiene:* Publica las series oficiales de tipo de cambio, UF, UTM, tasas de interés, cuentas nacionales y balanza de pagos, además de la normativa cambiaria aplicable a operaciones con el exterior.
- *Cómo leerla:* Toma de aquí toda serie que uses en una proyección y guarda la fecha de descarga. Si la empresa cobra o paga en moneda extranjera, la serie de tipo de cambio es el insumo para medir la exposición, no una referencia informativa.
- *Uso en esta clase:* aporta el marco de «Estadísticas macroeconómicas, tipo de cambio y UF» para determinar cuánta caja libera cada mejora en inventario, cobro o pago.

**Harvard Business Review Press — Financial Intelligence**  
<https://openlibrary.org/isbn/9781591397649> · verificado 2026-11-25

- *Qué contiene:* Explica a personas no financieras cómo leer estados financieros, márgenes, flujo de caja y capital de trabajo.
- *Cómo leerla:* Úsalo como marco conceptual para entender el porqué de la práctica, nunca como prueba de lo que exige la ley chilena; para eso están las fuentes oficiales de la clase.
- *Uso en esta clase:* aporta el marco de «Financial Intelligence» para determinar cuánta caja libera cada mejora en inventario, cobro o pago.

**McGraw-Hill — Principles of Corporate Finance**  
<https://openlibrary.org/isbn/9780071140539> · verificado 2026-11-25

- *Qué contiene:* Texto de finanzas corporativas: valor presente, riesgo, costo de capital y decisiones de inversión. Se usa como lectura de apoyo conceptual y no como fuente normativa.
- *Cómo leerla:* Úsalo como marco conceptual para entender el porqué de la práctica, nunca como prueba de lo que exige la ley chilena; para eso están las fuentes oficiales de la clase.
- *Uso en esta clase:* aporta el marco de «Principles of Corporate Finance» para determinar cuánta caja libera cada mejora en inventario, cobro o pago.

Complementos del repositorio: [glosario](../../../docs/19_GLOSSARY.md) ·
[ruta de lecturas](../../../docs/15_BOOKS_AND_LEARNING_PATH.md) ·
[catálogo de fuentes](../../../docs/16_OFFICIAL_SOURCE_CATALOG.md).

> [!IMPORTANT]
> Material educativo. Para una decisión real de alto impacto hay que verificar la fuente oficial
> vigente y validar con el profesional competente.

---

| Anterior | Índice | Siguiente |
|---|---|---|
| [← 114 · Flujo de caja de 13 semanas](../class-02-flujo-de-caja-de-13-semanas/README.md) | [Parte 09](../README.md) · [Programa](../../../README.md) | [116 · Punto de equilibrio →](../class-04-punto-de-equilibrio/README.md) |
