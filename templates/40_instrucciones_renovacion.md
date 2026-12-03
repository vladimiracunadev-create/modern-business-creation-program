# Instrucciones: renovación de créditos

Datos ficticios. Copia los archivos antes de editarlos.

## Plantilla 39: escenarios anuales

Una fila por escenario. Montos en la moneda indicada; tasas y porcentajes en fracción (`0.08` es 8 %). Las series
anuales se separan con `|` y deben tener el mismo largo.

| Columna | Qué escribir |
|---|---|
| `deuda`, `caja`, `caja_minima` | saldo del crédito, caja inicial y reserva que no quieres perforar |
| `ventas`, `variable`, `fijos` | ventas por año, fracción de costo variable y costos fijos anuales en efectivo |
| `tasas` | tasa anual efectiva vigente en cada año |
| `renovaciones` | fracción renovada al final de cada año |
| `costo_renovacion` | comisión sobre lo refinanciado |
| `otra_monto`, `otra_tasa` | crédito de otra entidad por la parte no renovada |
| `venta_activos`, `aporte` | efectivo que entra el año en que falta renovación |
| `reestructurar_en`, `plazo_reestructuracion`, `tasa_reestructuracion` | año, cuotas anuales y tasa del acuerdo |
| `supuesto` | obligatorio: qué estás suponiendo |

```bash
python scripts/herramientas_financieras.py renovacion templates/39_renovacion_credito.csv
python scripts/herramientas_financieras.py renovacion templates/39_renovacion_credito.csv --detalle parcial
```

## Plantilla 41: calendario de vencimientos

Una fila por deuda y mes (`mes` como `AAAA-MM`). El flujo disponible del mes se escribe una sola vez por mes.
`renovacion_supuesta` es la fracción que esperas renovar: ponla en `0` para ver el mes sin renovación.

```bash
python scripts/herramientas_financieras.py vencimientos templates/41_calendario_vencimientos.csv --caja 100000
```

## Límites

No incluye impuestos, tipo de cambio, preferencias entre acreedores ni costos de un procedimiento concursal.
