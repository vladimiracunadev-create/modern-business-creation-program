# Clase 248 — FX y riesgo cambiario

> **Parte 18 · Comercio exterior e internacionalización** — clase 10 de 14

**Estado de evidencia:** `VERIFICADO-FUENTE` · **Jurisdicción:** Chile-first · **Fecha base normativa:** 07-08-2026<br>
**Decisión que habilita:** medir la exposición cambiaria neta y decidir cómo se gestiona<br>
**Entregable:** cálculo de exposición cambiaria neta con política de calce y criterio de cobertura

## 🎯 Propósito

Medir la exposición cambiaria neta antes de contratar cobertura, porque cubrir sin conocerla puede aumentar el riesgo en vez de reducirlo.

## 📚 Resultados de aprendizaje

Al finalizar esta clase podrás:

1. **Definir** con precisión los cuatro conceptos de la tabla siguiente y usarlos para describir un caso real.
2. **Explicar** por qué esta materia condiciona decisiones de otras partes del programa.
3. **Decidir** —medir la exposición cambiaria neta y decidir cómo se gestiona— y justificar la decisión por escrito.
4. **Producir** el entregable de la clase y contrastarlo contra su criterio de aceptación.
5. **Distinguir** el dato estable del dato dinámico que exige revalidación en la fuente oficial.

## 🧩 Conceptos centrales

| Concepto | Comprensión verificable |
|---|---|
| **Riesgo cambiario** | Exposición a variaciones del tipo de cambio. |
| **Calce de monedas** | Correspondencia entre moneda de ingresos y de costos. |
| **Cobertura** | Instrumento que fija el tipo de cambio futuro. |
| **Exposición neta** | Diferencia entre activos y pasivos en moneda extranjera. |

## 🗺️ Modelo mental: La exposición cambiaria neta de una exportadora

> **La idea en una frase:** El riesgo cambiario se gestiona primero por calce natural, con costos en la misma moneda de los ingresos, y solo después con instrumentos financieros; cubrir sin conocer la exposición neta puede generar pérdidas.

![Esquema: La exposición cambiaria neta de una exportadora](modelo-mental.svg)

**Lectura guiada:** Las dos primeras barras se compensan parcialmente; la tercera es lo que realmente queda expuesto a la variación del tipo de cambio. Cubre esa parte, no los ingresos totales.

**Una analogía:** Es una balanza con pesas en ambos lados: solo importa la diferencia, que es lo que inclina el platillo.

## 📖 Desarrollo

### 1. El fondo del asunto

El riesgo cambiario se gestiona primero por calce natural —costos en la misma moneda de los ingresos— y solo después con instrumentos financieros. Cubrir sin conocer la exposición neta puede aumentar el riesgo en vez de reducirlo, al crear una posición contraria a la operación real.

### 2. Cómo se traduce en la práctica

Calcula tu exposición neta por moneda y por plazo. Busca el calce natural: contratar insumos o financiamiento en la misma moneda de tus ingresos. Cubre solo la parte neta que no quieres asumir, con instrumentos que entiendas y costo conocido. Define una política escrita: qué porcentaje cubres y quién autoriza. No uses coberturas con fines especulativos.

### 3. Marco aplicable y quién interviene

- Ordenanza de Aduanas y arancel aduanero chileno
- DL 825 en materia de exportación de bienes y servicios y recuperación de IVA exportador
- convenios para evitar la doble tributación suscritos por Chile
- Incoterms de la Cámara de Comercio Internacional
- Ley 21.850, art. 33 ter: crédito para servicios calificados como exportación por el Servicio Nacional de Aduanas, con tope de 75 UTM por trabajador

**Autoridades o contrapartes involucradas:** Servicio Nacional de Aduanas, SII, ProChile, Banco Central de Chile, SAG y SEREMI de Salud según producto.
**Profesionales de apoyo:** agente de aduana, abogado de comercio internacional, asesor tributario internacional, freight forwarder. La participación concreta depende del riesgo, del
tamaño de la empresa y de la actividad económica.

### 4. Los números, paso a paso

Una empresa exporta por 100.000 dólares al año y paga 60.000 dólares en insumos importados: su exposición neta es de 40.000 dólares. Si el dólar cae 10 %, pierde cerca de 4.000 dólares equivalentes en pesos, no 10.000. Si cubriera los 100.000 completos, estaría tomando una posición contraria en 60.000 que no tenía y podría perder si el dólar sube. Primero busca calzar más costos en dólares (cifras ilustrativas).

### 5. En qué se apoya

- **Principles of Corporate Finance** (McGraw-Hill): Brealey y Myers tratan la gestión del riesgo cambiario y el uso de coberturas como parte de las finanzas corporativas.
- **Registro de Prestadores de Servicios Financieros · Ley 21.521** (Comisión para el Mercado Financiero): La CMF supervisa a las entidades financieras que ofrecen instrumentos de cobertura, que conviene verificar antes de contratarlos.

*Las lecturas de apoyo ofrecen marcos conceptuales; lo que exige la ley chilena se verifica en las fuentes oficiales de esta clase.*

## 🌐 Entorno macrofinanciero: simulación de riesgo cambiario

[Guía de riesgo macrofinanciero](../../../docs/23_RIESGO_MACROFINANCIERO.md#3-fórmulas) · estado `GUIA-PRACTICA`; tasas,
tipos de cambio y programas son `DINAMICO`.

- **Qué ocurre:** El tipo de cambio se mueve entre el pedido, el pago y el cobro.
- **Por qué ocurre:** Responde a la economía local y externa, a las tasas y a la percepción de riesgo.
- **Cómo afecta a la empresa:** El margen de un importador puede reducirse o desaparecer aunque venda la misma cantidad.

| Indicador | Cálculo | Variables y condiciones |
|---|---|---|
| Margen | `venta − USD·tc − otros` | por operación |
| Tipo de cambio de equilibrio | `tc* = (venta − otros) / USD` | margen cero |

**Ejemplo con cifras ficticias:** US$100.000, venta $125.000.000 y otros $15.000.000: el margen es $20.000.000 a $900 y $2.000.000 a $1.080; el equilibrio es $1.100.

| Alternativa | Riesgo que introduce |
|---|---|
| Cobertura con una entidad autorizada | Costo y obligación |
| Cláusula de reajuste | Pérdida de clientes |
| Calce de ingresos y pagos en la misma moneda | No siempre es posible |

- **Información que falta para decidir:** Costo de la cobertura, plazos de pago y cobro y reacción de la demanda.
- **Cómo documentar la decisión:** Exposición por moneda y fecha, porcentaje cubierto, motivo y responsable.
- **Cómo evaluar el resultado:** Comparar el margen obtenido con el que se quiso proteger, sin juzgar la cobertura solo por lo que pasó después.

| Nivel | Qué se espera |
|---|---|
| **Inicial** | Cotiza con fecha de validez y anota el tipo de cambio usado. |
| **Intermedio** | Cubre lo comprometido según un umbral. |
| **Profesional** | Gestiona la exposición consolidada con política de cobertura y límites. |

**Actividad:** Simula tres tipos de cambio ficticios y define el nivel de alerta antes del equilibrio.

**Caso sintético:** [caso 3 de riesgo macrofinanciero](../../../case-studies/24-riesgo-macrofinanciero-siete-casos.md#caso-3-importadora-y-condiciones-cambiarias).
Calcula hasta dónde puede subir el dólar.

**Plantilla:** [Matriz de riesgo financiero](../../../templates/35_matriz_riesgo_financiero.csv)

- **Exposición cambiaria:** monto cuyo valor en pesos depende del tipo de cambio.
- **Cobertura cambiaria:** contrato o práctica que reduce esa sensibilidad.

*Las simulaciones no son predicciones ni recomendaciones universales.*

## 🏛️ Deuda pública y Debt-at-Risk

Tipo de cambio y crédito pueden empeorar a la vez; mide exposición neta, margen y liquidez semanal juntos.

**Actividad:** Resuelve la situación B y señala si falla primero el margen o la caja.

[Guía](../../../docs/24_DEUDA_PUBLICA_DEBT_AT_RISK.md) ·
[situación B](../../../case-studies/25-deuda-publica-tres-situaciones.md#situación-b-importadora-con-crédito-y-dólar-a-la-vez).
Los escenarios son ficticios: una variación de la deuda pública no fija la tasa de tu crédito.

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

Cálculo de exposición cambiaria neta con política de calce y criterio de cobertura.

Debe incluir decisión, supuestos, fuentes con fecha de consulta, responsable, riesgos
identificados y próximos pasos.

## 🏆 Reto verificable

Resuelve la misma materia para una segunda línea de negocio con distinta carga regulatoria y
explica por escrito **qué cambió, por qué y qué fuente lo determina**.

## ✅ Criterio de aceptación

- [ ] la exposición neta está calculada por período
- [ ] la política define cuándo se cubre y con qué límite
- [ ] cada afirmación regulatoria está referida a una fuente oficial con fecha de consulta;
- [ ] los datos dinámicos quedan marcados para revalidación;
- [ ] hay un responsable asignado y evidencia reproducible del trabajo.

## ⚠️ Errores frecuentes

**Propios de esta clase:**

- Cubrir sin haber calculado la exposición neta real.
- Asumir que el tipo de cambio se compensa solo en el largo plazo.

**Característicos de la parte 18:**

- Clasificar mal la partida arancelaria y pagar derechos o multas.
- Elegir un incoterm que traslada un riesgo logístico que la empresa no puede gestionar.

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

1. ¿Cuál es tu exposición neta por moneda y por período?
2. ¿Qué parte de tus costos puedes trasladar a la moneda de tus ingresos?
3. ¿Qué límite te fijaste para contratar cobertura y bajo qué condición?

## 🔗 Fuentes oficiales

**Comisión para el Mercado Financiero — Registro de Prestadores de Servicios Financieros · Ley 21.521**  
<https://www.cmfchile.cl/portal/principal/623/w4-article-60920.html> · verificado 2026-11-05

- *Qué contiene:* Establece qué servicios financieros tecnológicos requieren inscripción o autorización ante la CMF, con qué requisitos de capital, gobierno corporativo y gestión de riesgos.
- *Cómo leerla:* Califica primero tu servicio contra la lista de actividades reguladas; el nombre comercial no decide. Si califica, los requisitos de capital y gobierno son la variable que define si el modelo es viable, antes que el producto.
- *Uso en esta clase:* aporta el marco de «Registro de Prestadores de Servicios Financieros · Ley 21.521» para medir la exposición cambiaria neta y decidir cómo se gestiona.

**Biblioteca del Congreso Nacional · LeyChile — Normativa oficial consolidada**  
<https://www.bcn.cl/leychile/> · verificado 2026-11-05

- *Qué contiene:* Publica el texto oficial y consolidado de leyes, decretos y reglamentos, con la versión vigente a una fecha, el historial de modificaciones y la tramitación que las originó.
- *Cómo leerla:* Usa siempre el selector de versión vigente a la fecha en que ejecutarás el trámite, no la última publicada. Y lee el artículo transitorio: en normas en implantación gradual —jornada, datos personales— ahí está la fecha que realmente te aplica.
- *Uso en esta clase:* aporta el marco de «Normativa oficial consolidada» para medir la exposición cambiaria neta y decidir cómo se gestiona.

**Banco Central de Chile — Estadísticas macroeconómicas, tipo de cambio y UF**  
<https://www.bcentral.cl/> · verificado 2026-11-05

- *Qué contiene:* Publica las series oficiales de tipo de cambio, UF, UTM, tasas de interés, cuentas nacionales y balanza de pagos, además de la normativa cambiaria aplicable a operaciones con el exterior.
- *Cómo leerla:* Toma de aquí toda serie que uses en una proyección y guarda la fecha de descarga. Si la empresa cobra o paga en moneda extranjera, la serie de tipo de cambio es el insumo para medir la exposición, no una referencia informativa.
- *Uso en esta clase:* aporta el marco de «Estadísticas macroeconómicas, tipo de cambio y UF» para medir la exposición cambiaria neta y decidir cómo se gestiona.

**Fondo Monetario Internacional — Debt-at-Risk (IMF Working Paper 2025/086)**  
<https://doi.org/10.5089/9798229010122.001> · verificado 2026-12-03

- *Qué contiene:* Marco de regresión de cuantiles sobre la distribución de la deuda pública futura de países y su cola de riesgo.
- *Cómo leerla:* Aquí se leyó solo el resumen oficial; revisa muestra, método y límites en el texto antes de citar cifras.
- *Uso en esta clase:* aporta el marco de «Debt-at-Risk (IMF Working Paper 2025/086)» para medir la exposición cambiaria neta y decidir cómo se gestiona.

**McGraw-Hill — Principles of Corporate Finance**  
<https://openlibrary.org/isbn/9780071140539> · verificado 2026-11-25

- *Qué contiene:* Texto de finanzas corporativas: valor presente, riesgo, costo de capital y decisiones de inversión. Se usa como lectura de apoyo conceptual y no como fuente normativa.
- *Cómo leerla:* Úsalo como marco conceptual para entender el porqué de la práctica, nunca como prueba de lo que exige la ley chilena; para eso están las fuentes oficiales de la clase.
- *Uso en esta clase:* aporta el marco de «Principles of Corporate Finance» para medir la exposición cambiaria neta y decidir cómo se gestiona.

Complementos del repositorio: [glosario](../../../docs/19_GLOSSARY.md) ·
[ruta de lecturas](../../../docs/15_BOOKS_AND_LEARNING_PATH.md) ·
[catálogo de fuentes](../../../docs/16_OFFICIAL_SOURCE_CATALOG.md).

> [!IMPORTANT]
> Material educativo. Para una decisión real de alto impacto hay que verificar la fuente oficial
> vigente y validar con el profesional competente.

---

| Anterior | Índice | Siguiente |
|---|---|---|
| [← 247 · Medios de pago internacionales](../class-09-medios-de-pago-internacionales/README.md) | [Parte 18](../README.md) · [Programa](../../../README.md) | [249 · Contratos internacionales →](../class-11-contratos-internacionales/README.md) |
