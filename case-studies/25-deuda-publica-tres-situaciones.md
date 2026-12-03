# Deuda pública y condiciones financieras: tres situaciones

> **Casos sintéticos.** Empresas, tasas, tipos de cambio y shocks son inventados. No provienen del FMI ni predicen
> nada. Estado de evidencia: `GUIA-PRACTICA`.

Amplían los [siete casos macrofinancieros](24-riesgo-macrofinanciero-siete-casos.md) con lo que ellos no tenían: un
vencimiento por renovar, golpes simultáneos y flujo semanal. Teoría en la
[guía de Debt-at-Risk](../docs/24_DEUDA_PUBLICA_DEBT_AT_RISK.md). Los datos están en
[38_escenario_deuda_publica.json](../templates/38_escenario_deuda_publica.json):

```bash
python scripts/herramientas_financieras.py escenario templates/38_escenario_deuda_publica.json
```

**Fórmulas comunes.** Tasa mensual `(1 + anual)^(1/12) − 1`; cuota fija `M·i / (1 − (1+i)^−n)`; cobertura
`DSCR = flujo disponible / servicio de la deuda`; meses de supervivencia `caja disponible / −flujo`.

**Hecho, hipótesis y supuesto.** Hecho: el FMI publicó un marco sobre riesgo de deuda pública. Hipótesis: un deterioro
fiscal podría endurecer el crédito local. Supuesto: cada tasa, porcentaje renovado y tipo de cambio de abajo.

## Situación A: un crédito por renovar

Amplía el caso 1 (alza del costo del crédito) con un vencimiento y renovación parcial.

**Problema.** En la semana 8 vencen $80.000.000 en un entorno de mayor incertidumbre fiscal y crédito restrictivo.

**Datos.** Caja $30.000.000; ventas $70.000.000 al mes; costo variable 62 %; fijos $20.000.000; otro servicio de deuda
$1.500.000; renovación a 36 meses. Banco 1 financia $80.000.000 y un leasing $15.000.000 (HHI 0,73).

| Escenario | Supuesto | Cuota nueva | DSCR | Saldo mínimo 13 semanas |
|---|---|---:|---:|---:|
| Base | renueva 100 % a 12 % anual | $2.633.766 | 1,60 | $30.000.000 |
| Restrictivo | renueva 75 % a 18 %; ventas −5 % | $2.129.207 | 1,45 | $16.960.000 |
| Severo | renueva 50 % a 24 %; ventas −12 % | $1.521.522 | 1,13 | −$6.477.538 |

**Ejemplo resuelto.** En el escenario severo se renuevan $40.000.000: la cuota baja, pero los otros $40.000.000 se pagan
de una vez en la semana 8 y la caja queda negativa. Mirar solo cuota y DSCR habría escondido el problema.

**Alternativas.** Negociar la renovación meses antes; cotizar una segunda entidad; pedir un calendario de amortización
del saldo no renovado; acumular reserva; evaluar garantías estatales si la empresa califica. Cada una tiene costo,
plazo de aprobación y posibilidad de rechazo.

**Criterios de decisión.** Iniciar la gestión si el severo deja saldo negativo; no depender de líneas no comprometidas;
comparar costo total.

**Actividad.** ¿Qué porcentaje mínimo de renovación evita el saldo negativo? Cambia el archivo y compruébalo.

**Errores frecuentes.** Creer que la renovación está asegurada; leer la cuota menor como buena noticia.

**Conclusión y límites.** La decisión sugerida para discutir es negociar ahora y preparar un plan sin el 50 % del
vencimiento. No se modelan comisiones, garantías ni covenants.

## Situación B: importadora con crédito y dólar a la vez

Amplía el caso 3 (tipo de cambio) con financiamiento, cobros atrasados y liquidez semanal.

**Problema.** Se deterioran a la vez las condiciones financieras y el tipo de cambio.

**Datos.** Caja $25.000.000; ventas $120.000.000; otros costos variables 8 %; importa US$80.000 al mes (exposición en
moneda extranjera, sin cobertura); fijos $22.000.000; otro servicio $3.000.000; vencen $40.000.000 en la semana 6.

| Escenario | Supuesto | Margen bruto mensual | DSCR | Saldo mínimo 13 semanas |
|---|---|---:|---:|---:|
| Base | US$ a $950; renueva a 12 % | $34.400.000 | 2,55 | $25.000.000 |
| Restrictivo | US$ a $1.045; renueva 80 %; dos semanas de medio cobro | $26.800.000 | 1,05 | −$8.200.000 |
| Severo | US$ a $1.140; renueva 50 %; ventas −10 %; cuatro semanas de medio cobro | $17.280.000 | −1,17 | −$69.651.281 |

**Ejemplo resuelto.** En el restrictivo la empresa todavía gana al mes (flujo $236.183), pero el atraso de cobros la deja
sin caja en la semana 2: la necesidad de capital de trabajo llega antes que la pérdida.

**Alternativas.** Cubrir parte de la compra comprometida (tiene costo y obliga); ajustar precios (riesgo de perder
clientes); negociar plazo con el proveedor (puede encarecer); comprar menos (riesgo de quiebre); reforzar cobranza;
pedir capital de trabajo antes de necesitarlo.

**Criterios de decisión.** Tipo de cambio de alerta, saldo mínimo semanal y fecha límite para tener acuerdos.

**Actividad.** Calcula el efecto de cubrir la mitad de la compra a $980 suponiendo un costo que debes declarar.

**Errores frecuentes.** Estresar solo el dólar; confundir margen positivo con liquidez.

**Conclusión y límites.** Con estos supuestos, la liquidez falla antes que la rentabilidad. La demanda no responde al
precio en el modelo y los pagos al proveedor se reparten en forma pareja.

## Situación C: expandir con deuda o conservar liquidez

Amplía los casos 2 y 6 con runway, costo de oportunidad y dependencia de un banco.

**Problema.** Una tecnológica decide si toma deuda para crecer ante un escenario de estrés.

**Datos.** Caja $180.000.000; costo variable 25 %. Expandir: crédito $100.000.000 a 36 meses con un solo banco,
inversión $60.000.000, ventas $90.000.000 y fijos $78.000.000. Conservar: ventas $70.000.000 y fijos $55.000.000.

| Opción y escenario | Flujo mensual | Meses de supervivencia | Dependencia bancaria |
|---|---:|---:|---|
| Expandir, base (14 % anual) | −$13.877.812 | 15,9 | HHI 1,00 |
| Expandir, estrés (ventas −30 %, 20 % anual) | −$34.383.896 | 6,4 | HHI 1,00 |
| Conservar, base | −$2.500.000 | 72,0 | sin deuda |
| Conservar, estrés (ventas −30 %) | −$18.250.000 | 9,9 | sin deuda |

**Ejemplo resuelto.** Expandir en estrés: caja inicial 180 + 100 − 60 = $220.000.000; $220.000.000 / $34.383.896 =
6,4 meses. El DSCR sale negativo porque la operación no cubre ni los gastos: no hay flujo para la deuda.

**Costo de oportunidad.** Conservar renuncia a $20.000.000 de ventas mensuales supuestas. Esa renuncia no se mide solo
con este mes: depende de si el mercado seguirá disponible, algo que el modelo no sabe.

**Alternativas.** Expandir por etapas; capital de socios en vez de deuda; esperar a un gatillo; dos entidades.

**Criterios de decisión.** Meses mínimos de caja en estrés fijados antes (por ejemplo 12), gatillos de avance y de
aborto, y un plan de continuidad que no dependa del banco que presta.

**Actividad.** Diseña una expansión por etapas que mantenga al menos 12 meses en estrés.

**Errores frecuentes.** Proyectar solo el base; contar el crédito como ingreso; no incluir la inversión en la caja.

**Conclusión y límites.** Con el umbral de 12 meses ninguna de las dos opciones pasa el estrés: también conservar
necesita ajuste. No se modela la maduración de ventas, por lo que el base de expansión es optimista.

## Rúbrica

Se evalúa con la [rúbrica de la guía](../docs/24_DEUDA_PUBLICA_DEBT_AT_RISK.md#10-actividad-y-rúbrica): cálculo,
interpretación, riesgos, coherencia financiera, calidad de la decisión y distinción entre hecho, hipótesis y supuesto.

---

[← Inicio](../README.md) · [Siete casos](24-riesgo-macrofinanciero-siete-casos.md)
