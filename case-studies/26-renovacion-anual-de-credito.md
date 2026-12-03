# Renovar cada año: un crédito de US$1 millón en diez escenarios

> **Caso sintético.** Empresa, tasas y shocks son inventados. No es pronóstico ni recomendación.

Teoría en la [guía de renovación de créditos](../docs/25_RENOVACION_DE_CREDITOS.md). Datos en la
[plantilla 39](../templates/39_renovacion_credito.csv):

```bash
python scripts/herramientas_financieras.py renovacion templates/39_renovacion_credito.csv
```

No reemplaza los [siete casos](24-riesgo-macrofinanciero-siete-casos.md): sigue un mismo crédito durante seis años.

## La empresa

| Dato | Valor (US$) |
|---|---:|
| Ventas anuales | 2.000.000 |
| Costo variable (65 %) | 1.300.000 |
| Costos fijos en efectivo | 610.000 |
| Flujo disponible | 90.000 |
| Caja inicial | 100.000 |
| Caja mínima | 50.000 |
| Crédito que vence cada año | 1.000.000 |
| Comisión por renovar | 1 % |

Flujo = 2.000.000 × (1 − 0,65) − 610.000 = 90.000. Interés = principal × tasa. Caja final = caja + 90.000 − interés
− comisión − capital pagado.

## Ejemplo base: la deuda no sube y la caja desaparece

Supuesto: el banco renueva el 100 % cada año, a 6, 8, 10 y 12 % (y 12 % en los años 5 y 6).

| Año | Interés | Comisión | Vence | Refinanciado | DSCR | Caja final | Falta para el mínimo |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 60.000 | 10.000 | 1.000.000 | 1.000.000 | 1,29 | 120.000 | 0 |
| 2 | 80.000 | 10.000 | 1.000.000 | 1.000.000 | 1,00 | 120.000 | 0 |
| 3 | 100.000 | 10.000 | 1.000.000 | 1.000.000 | 0,82 | 100.000 | 0 |
| 4 | 120.000 | 10.000 | 1.000.000 | 1.000.000 | 0,69 | 60.000 | 0 |
| 5 | 120.000 | 10.000 | 1.000.000 | 1.000.000 | 0,69 | 20.000 | 30.000 |
| 6 | 120.000 | 10.000 | 1.000.000 | 1.000.000 | 0,69 | -20.000 | 70.000 |

El principal sigue en US$1.000.000 y el costo financiero suma US$660.000. En el año 5 quedan 6,0 meses de
supervivencia al ritmo de déficit; en el año 6 no alcanza.

## Los diez escenarios

| N.º | Escenario (nombre en la plantilla) | Cambio | Caja mínima | Primer año sin caja |
|---:|---|---|---:|---:|
| 1 | Renovación total (`garantizada`) | supuesto base | -20.000 | 6 |
| 2 | Renovación parcial (`parcial`) | 50 % al final del año 2 | -375.000 | 2 |
| 3 | Rechazo (`rechazada`) | 0 % al final del año 2 | -870.000 | 2 |
| 4 | Caída de ventas (`ventas`) | −5 % desde el año 2 | -195.000 | 4 |
| 5 | Más costos (`costos`) | variable 67 % | -260.000 | 3 |
| 6 | Cliente perdido (`cliente`) | −15 % de ventas desde el año 2 | -545.000 | 3 |
| 7 | Activos que rinden menos (`activos`) | sin renovación; se recuperan 300.000 y no 600.000 | -570.000 | 2 |
| 8 | Otra entidad (`otra_institucion`) | sin renovación; prestan 900.000 a 14 % | -159.000 | 3 |
| 9 | Reestructuración (`reestructuracion`) | 10 cuotas anuales a 10 % | -170.982 | 4 |
| 9b | Aporte y reestructuración (`aporte_y_reestructuracion`) | aporte 300.000; 15 cuotas a 9 % | 120.000 | ninguno |

**Lectura.** Cambiar de entidad o alargar el plazo no basta si el servicio sigue sobre el flujo. En 9b la empresa
se sostiene porque baja el capital y la tasa, y aun así su holgura es pequeña (DSCR 1,04): requiere que los socios
puedan aportar y que el acreedor acepte, y nada de eso está asegurado.

## Escenario 10: ¿cierre ordenado o insolvencia?

Un escenario sin caja no demuestra insolvencia. Hay que comparar activos, deudas y flujos. Supuesto al cierre del
año 1:

| Activo | Valor libro | Recuperable | Valor recuperable |
|---|---:|---:|---:|
| Caja | 120.000 | 100 % | 120.000 |
| Cuentas por cobrar | 250.000 | 80 % | 200.000 |
| Inventario | 300.000 | 50 % | 150.000 |
| Equipos | 600.000 | 40 % | 240.000 |
| Total | 1.270.000 | | 710.000 |

Obligaciones: banco 1.000.000 y proveedores 150.000, total 1.150.000. Brecha en liquidación: 440.000 (cubre 62 %).
A valor libro los activos superan las deudas; a valor de liquidación no. Con flujo positivo, un acuerdo puede dar más
a los acreedores que liquidar; con flujo negativo persistente (escenario 6), corresponde evaluar cierre ordenado,
reorganización o liquidación bajo la Ley 20.720 con asesoría. El cálculo no ordena preferencias ni costos del proceso.

## Trece semanas alrededor del vencimiento

Con caja 120.000, flujo anual 90.000, vencimiento en la semana 8, interés 80.000 y renovación de 50 % (se pagan
500.000), el saldo mínimo semanal es −446.154. Con renovación total se mantiene en 53.846. La función
`trece_semanas` reparte la operación en partes iguales.

## Respuestas resueltas

1. **De 6 % a 10 %.** El interés pasa de 60.000 a 100.000. Con comisión, el servicio es 110.000 contra 90.000 de
   flujo: los intereses solos ya superan el flujo y la diferencia sale de la caja.
2. **¿Deuda nueva para gastos anteriores?** En el base no se toma, pero la caja cubre el déficit; cuando se agota,
   en el año 6, faltan 70.000 para volver al mínimo. Pedirlos prestados sería financiar intereses con deuda.
3. **Renovación de 50 %.** Vencen 500.000 sin reemplazo y la caja queda en −375.000: hace falta 425.000 para volver
   al mínimo.
4. **¿Extender plazos?** Diez cuotas a 10 % son 162.745 al año contra 90.000 de flujo: no cabe.
5. **Caja a conservar.** Con interés 12 % el déficit anual es 40.000; para sostener tres años sin perforar el mínimo
   se necesitan 50.000 + 3 × 40.000 = 170.000 al comenzar ese período.
6. **Cuándo negociar.** Cuando la proyección muestra DSCR bajo 1 y el flujo no basta, antes de la renovación y antes
   de atrasarse: aquí, a más tardar en el año 2.

## Conclusiones educativas

- La deuda puede no crecer y la liquidez desaparecer: manda el servicio, no solo el saldo.
- Una renovación es una decisión de un tercero.
- Los apoyos deben alcanzar el capital que vence, no solo el interés.
- Negociar temprano conserva opciones; la insolvencia se demuestra con cifras.

---

[← Inicio](../README.md) · [Guía](../docs/25_RENOVACION_DE_CREDITOS.md)
