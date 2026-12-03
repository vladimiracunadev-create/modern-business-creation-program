# Clase 125 — Dashboard financiero del fundador

> **Parte 09 · Finanzas, caja, precios y economía unitaria** — clase 13 de 14

**Estado de evidencia:** `GUIA-PRACTICA` · **Jurisdicción:** Chile-first · **Fecha base normativa:** 07-08-2026<br>
**Decisión que habilita:** definir los pocos indicadores que la empresa revisará efectivamente<br>
**Entregable:** dashboard financiero de una página con indicador, fuente, frecuencia y umbral de acción

## 🎯 Propósito

Reducir el dashboard a los pocos indicadores que la empresa realmente revisará, con fuente, frecuencia y umbral de acción por cada uno.

## 📚 Resultados de aprendizaje

Al finalizar esta clase podrás:

1. **Definir** con precisión los cuatro conceptos de la tabla siguiente y usarlos para describir un caso real.
2. **Explicar** por qué esta materia condiciona decisiones de otras partes del programa.
3. **Decidir** —definir los pocos indicadores que la empresa revisará efectivamente— y justificar la decisión por escrito.
4. **Producir** el entregable de la clase y contrastarlo contra su criterio de aceptación.
5. **Distinguir** el dato estable del dato dinámico que exige revalidación en la fuente oficial.

## 🧩 Conceptos centrales

| Concepto | Comprensión verificable |
|---|---|
| **Dashboard financiero** | Conjunto reducido de indicadores para decidir. |
| **Frecuencia** | Cada cuánto se actualiza cada indicador. |
| **Umbral** | Valor que gatilla una acción. |
| **Fuente del dato** | Sistema del que proviene cada indicador. |

## 🗺️ Modelo mental: Las cinco preguntas del dashboard del fundador

> **La idea en una frase:** El dashboard del fundador cabe en una página y responde cinco preguntas: cuánta caja hay y para cuántas semanas, cuánto se vendió, con qué margen, cuánto se debe y cuánto le deben.

![Esquema: Las cinco preguntas del dashboard del fundador](modelo-mental.svg)

**Lectura guiada:** Cada satélite es una pregunta con una cifra. Más indicadores no producen más control: producen ruido. Si un indicador no cambia ninguna decisión, sobra.

**Piénsalo así:** Es el tablero de un auto: velocidad, combustible y temperatura; no necesitas cuarenta indicadores para llegar a destino.

## 📖 Desarrollo

### 1. El fondo del asunto

El dashboard del fundador cabe en una página y responde cinco preguntas: cuánta caja hay y para cuántas semanas, cuánto se vendió, con qué margen, cuánto se debe y cuánto le deben. Más indicadores no producen mejores decisiones; producen menos revisiones.

### 2. Cómo se traduce en la práctica

Elige los cinco indicadores que usarás, define su frecuencia, el umbral de alerta y de dónde sale cada dato. Prefiere datos que se actualicen solos. Revisa el dashboard en una reunión corta cada semana y deja registro de las decisiones. Cada seis meses, elimina un indicador que no cambió ninguna decisión y revisa si falta alguno.

### 3. Marco aplicable y quién interviene

- economía unitaria: CAC, LTV, payback, MRR, ARR, churn y NRR
- ciclo de conversión de efectivo y capital de trabajo
- costo de capital y evaluación de deuda

**Autoridades o contrapartes involucradas:** Banco Central de Chile, CMF, SII.
**Profesionales de apoyo:** CFO o controller, contador, asesor financiero. La participación concreta depende del riesgo, del
tamaño de la empresa y de la actividad económica.

### 4. Antes y después

Antes: un fundador recibe un reporte de 30 indicadores cada mes y no logra saber si la empresa tiene caja para el trimestre. Después: define una página semanal con cinco números, su umbral y la fuente del dato. En la primera semana ve que la caja alcanza para siete semanas y que dos clientes acumulan atrasos; llama a ambos y ajusta un pago. Ahora decide con datos de hoy y no con los del mes pasado (caso ilustrativo).

### 5. En qué se apoya

- **Financial Intelligence** (Harvard Business Review Press): Berman y Knight enseñan a elegir y leer los pocos indicadores financieros que realmente sirven para dirigir una empresa.
- **Lean Analytics** (O'Reilly): Croll y Yoskovitz recomiendan concentrarse en las métricas que más importan según la etapa, en lugar de medir todo.

*Las lecturas de apoyo ofrecen marcos conceptuales; lo que exige la ley chilena se verifica en las fuentes oficiales de esta clase.*

## 🌐 Entorno macrofinanciero: indicadores de exposición en el tablero

[Guía de riesgo macrofinanciero](../../../docs/23_RIESGO_MACROFINANCIERO.md#3-fórmulas) · estado `GUIA-PRACTICA`; tasas,
tipos de cambio y programas son `DINAMICO`.

- **Qué ocurre:** El tablero muestra el resultado del mes, pero no avisa cuánto cambiaría si el entorno cambia.
- **Por qué ocurre:** Faltan indicadores de sensibilidad: cobertura, vencimientos, concentración y exposición cambiaria.
- **Cómo afecta a la empresa:** Se decide con una foto favorable que puede deteriorarse en una sola renovación o alza del dólar.

| Indicador | Cálculo | Variables y condiciones |
|---|---|---|
| Cobertura de obligaciones | `(caja + líneas comprometidas) / obligaciones a 90 días` | solo líneas que el prestamista no puede retirar |
| Vencimientos a 12 meses | `deuda que vence / deuda total` | saldos a la fecha |

**Ejemplo con cifras ficticias:** Caja $18.000.000, línea comprometida $10.000.000 y obligaciones a 90 días $35.000.000 dan una cobertura de 0,80: no alcanza.

| Alternativa | Riesgo que introduce |
|---|---|
| Sumar pocos indicadores con umbral | Más trabajo de captura |
| Automatizar datos | Errores silenciosos |
| Mantener el tablero actual | Se pierde el aviso temprano |

- **Información que falta para decidir:** Condiciones de las líneas, calendario de deuda y saldos en moneda extranjera.
- **Cómo documentar la decisión:** Fórmula, fuente, umbral, dueño y acción por indicador.
- **Cómo evaluar el resultado:** Verificar si cada alerta produjo una acción y eliminar la que nunca informa.

| Nivel | Qué se espera |
|---|---|
| **Inicial** | Mira los meses de caja cada semana. |
| **Intermedio** | Añade cobertura, vencimientos y peso del mayor cliente. |
| **Profesional** | Integra límites aprobados y reporte periódico al directorio o consejo. |

**Actividad:** Agrega al tablero tres indicadores de exposición con su umbral y la acción asociada.

**Caso sintético:** [caso 5 de riesgo macrofinanciero](../../../case-studies/24-riesgo-macrofinanciero-siete-casos.md#caso-5-dependencia-de-un-solo-banco).
Construye el indicador que habría mostrado la dependencia.

**Plantilla:** [Tablero macrofinanciero](../../../templates/37_tablero_macrofinanciero.csv)

- **Umbral:** valor que obliga a actuar.
- **Línea comprometida:** crédito que el prestamista no puede retirar libremente.

*Las simulaciones no son predicciones ni recomendaciones universales.*

## 🏛️ Deuda pública y Debt-at-Risk

El tablero muestra por escenario cuota, cobertura, saldo mínimo, semana negativa y concentración, con fecha y supuestos.

**Actividad:** Ejecuta el tablero con tus cifras ficticias y marca qué indicador dispararía una reunión.

[Guía](../../../docs/24_DEUDA_PUBLICA_DEBT_AT_RISK.md) ·
[situación A](../../../case-studies/25-deuda-publica-tres-situaciones.md#situación-a-un-crédito-por-renovar).
Los escenarios son ficticios: una variación de la deuda pública no fija la tasa de tu crédito.

## 🔁 Renovación de créditos

El tablero lleva vencimientos, cobertura, caja mínima y alertas con fecha.

- **Fórmula:** `DSCR = flujo / (intereses + costos + capital pagado)`
- **Ejercicio:** Arma el calendario de vencimientos y define la alerta que convoca a la dirección.
- **Error frecuente:** Mirar solo el saldo de la deuda.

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

Dashboard financiero de una página con indicador, fuente, frecuencia y umbral de acción.

Debe incluir decisión, supuestos, fuentes con fecha de consulta, responsable, riesgos
identificados y próximos pasos.

## 🏆 Reto verificable

Resuelve la misma materia para una segunda línea de negocio con distinta carga regulatoria y
explica por escrito **qué cambió, por qué y qué fuente lo determina**.

## ✅ Criterio de aceptación

- [ ] cada indicador tiene fuente, frecuencia y umbral
- [ ] el dashboard cabe en una página
- [ ] cada afirmación regulatoria está referida a una fuente oficial con fecha de consulta;
- [ ] los datos dinámicos quedan marcados para revalidación;
- [ ] hay un responsable asignado y evidencia reproducible del trabajo.

## ⚠️ Errores frecuentes

**Propios de esta clase:**

- Construir un dashboard con cuarenta indicadores que nadie revisa.
- Incluir indicadores cuya fuente de datos no está automatizada ni es confiable.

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

1. ¿Cuántos indicadores revisas efectivamente cada semana?
2. ¿Cada indicador tiene una fuente automatizada y confiable?
3. ¿Qué umbral de cada indicador gatilla una acción concreta y cuál?

## 🔗 Fuentes oficiales

**Biblioteca del Congreso Nacional · LeyChile — Normativa oficial consolidada**  
<https://www.bcn.cl/leychile/> · verificado 2026-11-05

- *Qué contiene:* Publica el texto oficial y consolidado de leyes, decretos y reglamentos, con la versión vigente a una fecha, el historial de modificaciones y la tramitación que las originó.
- *Cómo leerla:* Usa siempre el selector de versión vigente a la fecha en que ejecutarás el trámite, no la última publicada. Y lee el artículo transitorio: en normas en implantación gradual —jornada, datos personales— ahí está la fecha que realmente te aplica.
- *Uso en esta clase:* aporta el marco de «Normativa oficial consolidada» para definir los pocos indicadores que la empresa revisará efectivamente.

**Servicio de Impuestos Internos — Nuevos contribuyentes, inicio de actividades y DTE**  
<https://www.sii.cl/ayudas/nuevos_contribuyentes/boleta-vys-facturador.html> · verificado 2026-11-05

- *Qué contiene:* Reúne el circuito completo del contribuyente nuevo: obtención de RUT, declaración de inicio de actividades, elección de códigos de actividad económica y habilitación para emitir documentos tributarios electrónicos.
- *Cómo leerla:* Sepáralo en dos actos distintos que la página trata seguidos: el RUT identifica, el inicio de actividades habilita. Lo que te bloquea para facturar casi siempre está en el segundo, no en el primero.
- *Uso en esta clase:* aporta el marco de «Nuevos contribuyentes, inicio de actividades y DTE» para definir los pocos indicadores que la empresa revisará efectivamente.

**Corporación de Fomento de la Producción — Innovación, inversión y garantías**  
<https://www.corfo.cl/> · verificado 2026-11-05

- *Qué contiene:* Reúne los instrumentos de fomento a la innovación y la inversión, incluidos programas de capital semilla, escalamiento, garantías y cobertura de riesgo para el sistema financiero.
- *Cómo leerla:* Filtra por etapa de la empresa antes que por monto. Y verifica el componente de innovación que exige cada instrumento: presentar una expansión comercial como innovación es la causa más común de rechazo.
- *Uso en esta clase:* aporta el marco de «Innovación, inversión y garantías» para definir los pocos indicadores que la empresa revisará efectivamente.

**Banco Central de Chile — Estadísticas macroeconómicas, tipo de cambio y UF**  
<https://www.bcentral.cl/> · verificado 2026-11-05

- *Qué contiene:* Publica las series oficiales de tipo de cambio, UF, UTM, tasas de interés, cuentas nacionales y balanza de pagos, además de la normativa cambiaria aplicable a operaciones con el exterior.
- *Cómo leerla:* Toma de aquí toda serie que uses en una proyección y guarda la fecha de descarga. Si la empresa cobra o paga en moneda extranjera, la serie de tipo de cambio es el insumo para medir la exposición, no una referencia informativa.
- *Uso en esta clase:* aporta el marco de «Estadísticas macroeconómicas, tipo de cambio y UF» para definir los pocos indicadores que la empresa revisará efectivamente.

**Fondo Monetario Internacional — Debt-at-Risk (IMF Working Paper 2025/086)**  
<https://doi.org/10.5089/9798229010122.001> · verificado 2026-12-03

- *Qué contiene:* Marco de regresión de cuantiles sobre la distribución de la deuda pública futura de países y su cola de riesgo.
- *Cómo leerla:* Aquí se leyó solo el resumen oficial; revisa muestra, método y límites en el texto antes de citar cifras.
- *Uso en esta clase:* aporta el marco de «Debt-at-Risk (IMF Working Paper 2025/086)» para definir los pocos indicadores que la empresa revisará efectivamente.

**Harvard Business Review Press — Financial Intelligence**  
<https://openlibrary.org/isbn/9781591397649> · verificado 2026-11-25

- *Qué contiene:* Explica a personas no financieras cómo leer estados financieros, márgenes, flujo de caja y capital de trabajo.
- *Cómo leerla:* Úsalo como marco conceptual para entender el porqué de la práctica, nunca como prueba de lo que exige la ley chilena; para eso están las fuentes oficiales de la clase.
- *Uso en esta clase:* aporta el marco de «Financial Intelligence» para definir los pocos indicadores que la empresa revisará efectivamente.

**O'Reilly — Lean Analytics**  
<https://openlibrary.org/isbn/9781449335717> · verificado 2026-11-25

- *Qué contiene:* Propone métricas por etapa de una startup y cómo elegir la métrica que importa en cada momento.
- *Cómo leerla:* Úsalo como marco conceptual para entender el porqué de la práctica, nunca como prueba de lo que exige la ley chilena; para eso están las fuentes oficiales de la clase.
- *Uso en esta clase:* aporta el marco de «Lean Analytics» para definir los pocos indicadores que la empresa revisará efectivamente.

Complementos del repositorio: [glosario](../../../docs/19_GLOSSARY.md) ·
[ruta de lecturas](../../../docs/15_BOOKS_AND_LEARNING_PATH.md) ·
[catálogo de fuentes](../../../docs/16_OFFICIAL_SOURCE_CATALOG.md).

> [!IMPORTANT]
> Material educativo. Para una decisión real de alto impacto hay que verificar la fuente oficial
> vigente y validar con el profesional competente.

---

| Anterior | Índice | Siguiente |
|---|---|---|
| [← 124 · Escenarios base, estrés y supervivencia](../class-12-escenarios-base-estres-y-supervivencia/README.md) | [Parte 09](../README.md) · [Programa](../../../README.md) | [126 · Reglas de caja y reservas →](../class-14-reglas-de-caja-y-reservas/README.md) |
