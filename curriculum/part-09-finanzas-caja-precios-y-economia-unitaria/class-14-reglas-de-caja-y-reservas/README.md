# Clase 126 — Reglas de caja y reservas

> **Parte 09 · Finanzas, caja, precios y economía unitaria** — clase 14 de 14

**Estado de evidencia:** `GUIA-PRACTICA` · **Jurisdicción:** Chile-first · **Fecha base normativa:** 07-08-2026<br>
**Decisión que habilita:** fijar reglas de segregación, caja mínima, reservas y disposición por categoría de fondos<br>
**Entregable:** política de tesorería con mapa de titularidad, cuentas separadas, autorizaciones, reservas y regla de retiros

## 🎯 Propósito

Separar patrimonios y fijar reglas de disposición para que fondos de terceros, impuestos y reservas nunca financien informalmente la operación.

## 📚 Resultados de aprendizaje

Al finalizar esta clase podrás:

1. **Definir** con precisión los cuatro conceptos de la tabla siguiente y usarlos para describir un caso real.
2. **Explicar** por qué esta materia condiciona decisiones de otras partes del programa.
3. **Decidir** —fijar reglas de segregación, caja mínima, reservas y disposición por categoría de fondos— y justificar la decisión por escrito.
4. **Producir** el entregable de la clase y contrastarlo contra su criterio de aceptación.
5. **Distinguir** el dato estable del dato dinámico que exige revalidación en la fuente oficial.

## 🧩 Conceptos centrales

| Concepto | Comprensión verificable |
|---|---|
| **Caja mínima** | Saldo propio bajo el cual se activan medidas de contingencia. |
| **Fondos de terceros** | Recursos recibidos con titularidad, destino o disponibilidad restringidos. |
| **Segregación patrimonial** | Separación jurídica, contable, bancaria y operativa entre patrimonios. |
| **Regla de disposición** | Criterio de autorización para usar o transferir cada categoría de fondos. |

## 🗺️ Modelo mental: Cada peso tiene un dueño y una regla

> **La idea en una frase:** La política de tesorería debe distinguir caja propia, impuestos, garantías y fondos de terceros; estos últimos no se convierten en financiamiento por estar disponibles en una cuenta.

![Esquema: Cada peso tiene un dueño y una regla](modelo-mental.svg)

**Cómo leerlo:** Cada capa es dinero con un dueño y una regla de uso distintos. Mezclarlas en una sola cuenta hace invisible lo que se debe, y usar las de abajo para operar es riesgo grave.

**Para recordarlo:** Es el dinero de un condominio: parte es del administrador, parte de los gastos comunes y parte de un fondo de reserva; mezclarlas es desorden y puede ser delito.

## 📖 Desarrollo

### 1. El fondo del asunto

La política de tesorería debe distinguir caja propia, impuestos, garantías y fondos de terceros. Estos últimos no se convierten en financiamiento operativo por estar disponibles en una cuenta. El caso FTX/Alameda refuerza la necesidad de cuentas, auxiliares, permisos y conciliaciones separadas, con doble autorización para movimientos excepcionales; la obligación chilena concreta depende del contrato y de la regulación aplicable a la actividad.

### 2. Cómo se traduce en la práctica

Abre cuentas o subcuentas separadas para impuestos, garantías y fondos de terceros. Define una caja mínima para la operación y las reglas de disposición por categoría: quién puede mover cada fondo y con qué autorización. Concilia por separado y revisa mensualmente que los fondos de terceros estén íntegros. Los fondos de terceros se administran como depósito, no como financiamiento.

### 3. Marco aplicable y quién interviene

- economía unitaria: CAC, LTV, payback, MRR, ARR, churn y NRR
- ciclo de conversión de efectivo y capital de trabajo
- costo de capital y evaluación de deuda

**Autoridades o contrapartes involucradas:** Banco Central de Chile, CMF, SII.
**Profesionales de apoyo:** CFO o controller, contador, asesor financiero. La participación concreta depende del riesgo, del
tamaño de la empresa y de la actividad económica.

### 4. Un error y su corrección

El error: una plataforma que retiene dinero de clientes por servicios todavía no prestados usa ese saldo para pagar sueldos y marketing mientras crece. Cuando un grupo de clientes pide devoluciones al mismo tiempo, no puede responder. La corrección: cuentas separadas por tipo de fondo, saldo mínimo de cada una, reglas escritas de disposición y conciliación independiente. El caso FTX muestra la gravedad de mezclar fondos propios y de clientes (caso ilustrativo).

### 5. En qué se apoya

- **FTX y Alameda: condena y sentencia de Samuel Bankman-Fried** (Departamento de Justicia de Estados Unidos): El Departamento de Justicia de EE. UU. informa la condena del fundador de FTX por el uso indebido de fondos de clientes, ejemplo extremo de la mezcla de fondos propios y ajenos.
- **Nuevos contribuyentes, inicio de actividades y DTE** (Servicio de Impuestos Internos): El SII informa las obligaciones de enterar IVA y retenciones, que constituyen dinero del fisco que debe reservarse.

*Las lecturas de apoyo ofrecen marcos conceptuales; lo que exige la ley chilena se verifica en las fuentes oficiales de esta clase.*

## 🌐 Entorno macrofinanciero: reservas operacionales y cobertura de obligaciones

[Guía de riesgo macrofinanciero](../../../docs/23_RIESGO_MACROFINANCIERO.md#6-decisiones-de-dirección) · estado `GUIA-PRACTICA`; tasas,
tipos de cambio y programas son `DINAMICO`.

- **Qué ocurre:** Cuando el crédito se restringe, la reserva propia es la fuente que no depende de la voluntad de un tercero.
- **Por qué ocurre:** Los prestamistas reducen exposición justo en los períodos en que muchas empresas piden a la vez.
- **Cómo afecta a la empresa:** Sin reserva, una demora de cobro obliga a atrasar sueldos, impuestos o proveedores.

| Indicador | Cálculo | Variables y condiciones |
|---|---|---|
| Reserva objetivo | `R = egresos fijos mensuales × meses a cubrir` | meses según volatilidad y tiempo de reacción |
| Meses de caja | `m = caja / quema neta mensual` | quema en efectivo |

**Ejemplo con cifras ficticias:** Con egresos fijos de $17.500.000 y objetivo de tres meses, la reserva es $52.500.000.

| Alternativa | Riesgo que introduce |
|---|---|
| Acumular desde el margen | Crecimiento más lento |
| Línea de respaldo | Costo y posibilidad de cierre |
| Retirar utilidades | Empresa sin colchón |

- **Información que falta para decidir:** Volatilidad histórica de la caja y tiempo que toma reducir costos o conseguir fondos.
- **Cómo documentar la decisión:** Regla escrita: monto objetivo, cuándo se usa, quién autoriza y cómo se repone.
- **Cómo evaluar el resultado:** Revisar cada trimestre el saldo contra el objetivo y los usos realizados.

| Nivel | Qué se espera |
|---|---|
| **Inicial** | Separa una cuenta y aporta un porcentaje fijo de cada cobro. |
| **Intermedio** | Calcula el objetivo en meses de egresos y define cómo se repone. |
| **Profesional** | Gestiona liquidez por sociedad, moneda y escenario con colocaciones de bajo riesgo. |

**Actividad:** Redacta tu regla de reserva con monto, condiciones de uso y plazo de reposición.

**Caso sintético:** [caso 6 de riesgo macrofinanciero](../../../case-studies/24-riesgo-macrofinanciero-siete-casos.md#caso-6-expansión-endeudamiento-o-conservación-de-liquidez).
Compara cuánto resiste cada opción con su caja.

**Plantilla:** [Plan de continuidad financiera](../../../templates/36_plan_continuidad_financiera.md)

- **Reserva de liquidez:** recursos disponibles para absorber un golpe.
- **Quema neta:** egresos menos ingresos en efectivo por período.

*Las simulaciones no son predicciones ni recomendaciones universales.*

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

Política de tesorería con mapa de titularidad, cuentas separadas, autorizaciones, reservas y regla de retiros.

Debe incluir decisión, supuestos, fuentes con fecha de consulta, responsable, riesgos
identificados y próximos pasos.

## 🏆 Reto verificable

Resuelve la misma materia para una segunda línea de negocio con distinta carga regulatoria y
explica por escrito **qué cambió, por qué y qué fuente lo determina**.

## ✅ Criterio de aceptación

- [ ] cada saldo tiene propietario económico, cuenta, auxiliar, uso permitido y responsable definidos
- [ ] los movimientos excepcionales exigen autorización previa, evidencia y revisión independiente
- [ ] cada afirmación regulatoria está referida a una fuente oficial con fecha de consulta;
- [ ] los datos dinámicos quedan marcados para revalidación;
- [ ] hay un responsable asignado y evidencia reproducible del trabajo.

## ⚠️ Errores frecuentes

**Propios de esta clase:**

- Usar fondos de clientes o terceros como capital de trabajo por una necesidad transitoria.
- Suponer que una separación contable basta sin separación bancaria, permisos y conciliación.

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

1. ¿Qué saldos administras que pertenecen económica o jurídicamente a terceros?
2. ¿Qué control técnico impide usarlos para pagar gastos propios?
3. ¿Quién autoriza, concilia y revisa una transferencia excepcional?

## 🔗 Fuentes oficiales

**Servicio de Impuestos Internos — Nuevos contribuyentes, inicio de actividades y DTE**  
<https://www.sii.cl/ayudas/nuevos_contribuyentes/boleta-vys-facturador.html> · verificado 2026-11-05

- *Qué contiene:* Reúne el circuito completo del contribuyente nuevo: obtención de RUT, declaración de inicio de actividades, elección de códigos de actividad económica y habilitación para emitir documentos tributarios electrónicos.
- *Cómo leerla:* Sepáralo en dos actos distintos que la página trata seguidos: el RUT identifica, el inicio de actividades habilita. Lo que te bloquea para facturar casi siempre está en el segundo, no en el primero.
- *Uso en esta clase:* aporta el marco de «Nuevos contribuyentes, inicio de actividades y DTE» para fijar reglas de segregación, caja mínima, reservas y disposición por categoría de fondos.

**Departamento de Justicia de Estados Unidos — FTX y Alameda: condena y sentencia de Samuel Bankman-Fried**  
<https://www.justice.gov/archives/opa/pr/samuel-bankman-fried-sentenced-25-years-his-orchestration-multiple-fraudulent-schemes> · verificado 2026-11-05

- *Qué contiene:* Resume la condena dictada tras juicio y la sentencia de marzo de 2024, incluidos hechos acreditados sobre fondos de clientes, privilegios de Alameda, información financiera y ocultamiento a clientes, inversionistas y prestamistas.
- *Cómo leerla:* Úsala para estudiar segregación de fondos, partes relacionadas, autorización, tesorería y evidencia de gobierno. No copies tipos penales ni reglas estadounidenses a Chile: contrasta cada obligación local con contrato, actividad y norma chilena aplicable.
- *Uso en esta clase:* aporta el marco de «FTX y Alameda: condena y sentencia de Samuel Bankman-Fried» para fijar reglas de segregación, caja mínima, reservas y disposición por categoría de fondos.

**Banco Central de Chile — Estadísticas macroeconómicas, tipo de cambio y UF**  
<https://www.bcentral.cl/> · verificado 2026-11-05

- *Qué contiene:* Publica las series oficiales de tipo de cambio, UF, UTM, tasas de interés, cuentas nacionales y balanza de pagos, además de la normativa cambiaria aplicable a operaciones con el exterior.
- *Cómo leerla:* Toma de aquí toda serie que uses en una proyección y guarda la fecha de descarga. Si la empresa cobra o paga en moneda extranjera, la serie de tipo de cambio es el insumo para medir la exposición, no una referencia informativa.
- *Uso en esta clase:* aporta el marco de «Estadísticas macroeconómicas, tipo de cambio y UF» para fijar reglas de segregación, caja mínima, reservas y disposición por categoría de fondos.

Complementos del repositorio: [glosario](../../../docs/19_GLOSSARY.md) ·
[ruta de lecturas](../../../docs/15_BOOKS_AND_LEARNING_PATH.md) ·
[catálogo de fuentes](../../../docs/16_OFFICIAL_SOURCE_CATALOG.md).

> [!IMPORTANT]
> Material educativo. Para una decisión real de alto impacto hay que verificar la fuente oficial
> vigente y validar con el profesional competente.

---

| Anterior | Índice | Siguiente |
|---|---|---|
| [← 125 · Dashboard financiero del fundador](../class-13-dashboard-financiero-del-fundador/README.md) | [Parte 09](../README.md) · [Programa](../../../README.md) | [127 · Anatomía de un contrato comercial →](../../part-10-contratos-y-arquitectura-legal-operativa/class-01-anatomia-de-un-contrato-comercial/README.md) |
