#!/usr/bin/env python3
"""Calculadoras didácticas de riesgo financiero empresarial.

Todos los datos por defecto son ficticios. Los resultados son aritmética sobre
supuestos declarados: no son pronósticos, ofertas de crédito ni recomendaciones.

Uso:
  python scripts/herramientas_financieras.py casos
  python scripts/herramientas_financieras.py capacidad --flujo 3000000 --servicio 2000000
  python scripts/herramientas_financieras.py tasas --monto 60000000 --plazo 36 --tasas 0.010 0.015
  python scripts/herramientas_financieras.py cambiario --usd 100000 --venta 125000000 \
      --otros 15000000 --tc 900 990 1080
  python scripts/herramientas_financieras.py estres --caja 18000000 --ventas 40000000 \
      --variable 0.55 --fijos 15000000 --deuda 2500000 --caida 0.25
  python scripts/herramientas_financieras.py flujo --saldo 8000000 \
      --cobros 5e6 4e6 3e6 --pagos 6e6 6e6 6e6
  python scripts/herramientas_financieras.py concentracion 70000000 20000000 10000000
  python scripts/herramientas_financieras.py convertir-tasa --anual 0.18
  python scripts/herramientas_financieras.py percentiles 60 62 63 65 68 71 75 80
  python scripts/herramientas_financieras.py escenario templates/38_escenario_deuda_publica.json
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import date
from pathlib import Path

SEMANAS = 13


def cuota(monto: float, tasa_mensual: float, meses: int) -> float:
    """Cuota fija (sistema francés): M·i / (1 − (1+i)^−n)."""
    if meses <= 0:
        raise ValueError("el plazo debe ser positivo")
    if monto < 0 or tasa_mensual < 0:
        raise ValueError("monto y tasa no pueden ser negativos")
    if tasa_mensual == 0:
        return monto / meses
    return monto * tasa_mensual / (1 - (1 + tasa_mensual) ** -meses)


def cobertura_deuda(flujo_disponible: float, servicio_deuda: float) -> float:
    """Veces que el flujo disponible del período cubre intereses más capital."""
    if servicio_deuda <= 0:
        raise ValueError("sin servicio de deuda no hay razón de cobertura")
    return flujo_disponible / servicio_deuda


def cambiario(usd: float, venta: float, otros: float, tipo_cambio: float) -> dict:
    """Resultado de una importación pagada en dólares y vendida en pesos."""
    costo = usd * tipo_cambio
    margen = venta - costo - otros
    return {
        "costo": costo,
        "margen": margen,
        "margen_pct": margen / venta,
        "tc_equilibrio": (venta - otros) / usd,
    }


def estres(caja: float, ventas: float, variable: float, fijos: float, deuda: float,
           caida: float = 0.0, alza_costo: float = 0.0, alza_deuda: float = 0.0) -> dict:
    """Flujo mensual bajo un escenario y meses de caja si el flujo es negativo.

    `variable` es la fracción de la venta que se va en costo variable; `caida`,
    `alza_costo` y `alza_deuda` son variaciones proporcionales.
    """
    ventas_e = ventas * (1 - caida)
    flujo = ventas_e - ventas_e * variable * (1 + alza_costo) - fijos - deuda * (1 + alza_deuda)
    return {"ventas": ventas_e, "flujo": flujo,
            "meses": caja / -flujo if flujo < 0 else None}


def flujo_semanal(saldo: float, cobros: list[float], pagos: list[float]) -> dict:
    """Saldo acumulado semana a semana, con el mínimo y la primera semana negativa."""
    if len(cobros) != len(pagos) or not cobros:
        raise ValueError("cobros y pagos deben tener el mismo número de semanas")
    saldos = []
    for entra, sale in zip(cobros, pagos):
        saldo += entra - sale
        saldos.append(saldo)
    negativa = next((i for i, s in enumerate(saldos, 1) if s < 0), None)
    return {"saldos": saldos, "minimo": min(saldos), "semana_negativa": negativa}


def concentracion(montos: list[float]) -> dict:
    """Peso del mayor financista e índice de Herfindahl-Hirschman (0 a 1)."""
    total = sum(montos)
    if total <= 0:
        raise ValueError("el financiamiento total debe ser positivo")
    pesos = [m / total for m in montos]
    return {"mayor": max(pesos), "hhi": sum(p * p for p in pesos)}


def casos() -> dict:
    """Recalcula las cifras de los siete casos de case-studies/24."""
    c1a, c1b = cuota(60e6, 0.010, 36), cuota(60e6, 0.016, 36)
    runway = lambda caja, quema: caja / quema  # noqa: E731
    imp = {tc: cambiario(100_000, 125e6, 15e6, tc) for tc in (900, 990, 1080)}
    pyme_base = estres(18e6, 40e6, 0.55, 15e6, 2.5e6)
    pyme_crisis = estres(18e6, 40e6, 0.55, 15e6, 2.5e6, caida=0.25)
    banco = concentracion([70e6])
    mezcla = concentracion([42e6, 18e6, 10e6])
    expandir = estres(25e6, 80e6, 0.60, 24e6, cuota(50e6, 0.013, 36) + 3e6, caida=0.20)
    conservar = estres(55e6, 60e6, 0.60, 18e6, 3e6, caida=0.20)
    crisis = flujo_semanal(
        12e6,
        [9e6, 8e6, 7e6, 6e6, 6e6, 6e6, 7e6, 7e6, 7e6, 8e6, 8e6, 8e6, 8e6],
        [10e6, 11e6, 9e6, 12e6, 9e6, 9e6, 9e6, 9e6, 9e6, 8e6, 8e6, 8e6, 8e6],
    )
    plan = flujo_semanal(
        12e6,
        [9e6, 8e6, 7e6, 11e6, 6e6, 6e6, 7e6, 7e6, 7e6, 8e6, 8e6, 8e6, 8e6],
        [10e6, 11e6, 7e6, 10e6, 7e6, 7e6, 7e6, 7e6, 7e6, 6e6, 6e6, 6e6, 6e6],
    )
    return {
        "1. Alza del costo del crédito": {
            "cuota_antes": c1a, "cuota_despues": c1b, "alza_cuota": c1b - c1a,
            "dscr_antes": cobertura_deuda(2.6e6, c1a),
            "dscr_despues": cobertura_deuda(2.6e6, c1b),
        },
        "2. Tecnológica sin ronda": {
            "meses_actual": runway(240e6, 30e6), "meses_ajuste": runway(240e6, 18e6),
        },
        "3. Importadora y tipo de cambio": {
            "margen_900": imp[900]["margen"], "margen_990": imp[990]["margen"],
            "margen_1080": imp[1080]["margen"], "tc_equilibrio": imp[900]["tc_equilibrio"],
        },
        "4. PYME con caída de ingresos": {
            "flujo_base": pyme_base["flujo"], "flujo_crisis": pyme_crisis["flujo"],
            "meses_caja": pyme_crisis["meses"],
        },
        "5. Un solo banco": {
            "hhi_actual": banco["hhi"], "hhi_diversificado": mezcla["hhi"],
            "mayor_diversificado": mezcla["mayor"],
        },
        "6. Expandir, endeudar o conservar": {
            "flujo_expandir": expandir["flujo"], "meses_expandir": expandir["meses"],
            "flujo_conservar": conservar["flujo"],
        },
        "7. Continuidad en crisis": {
            "saldo_minimo": crisis["minimo"], "semana_negativa": crisis["semana_negativa"],
            "saldo_final": crisis["saldos"][-1],
            "saldo_minimo_con_plan": plan["minimo"],
            "saldo_final_con_plan": plan["saldos"][-1],
        },
    }


def tasa_mensual(tasa_anual_efectiva: float) -> float:
    """Convierte una tasa anual efectiva en su equivalente mensual (no es anual / 12)."""
    if tasa_anual_efectiva < 0:
        raise ValueError("la tasa no puede ser negativa")
    return (1 + tasa_anual_efectiva) ** (1 / 12) - 1


def percentil(valores: list[float], p: float) -> float:
    """Percentil p (0 a 100) con interpolación lineal."""
    if not valores or not 0 <= p <= 100:
        raise ValueError("se necesitan valores y un percentil entre 0 y 100")
    orden = sorted(valores)
    posicion = (len(orden) - 1) * p / 100
    bajo = int(posicion)
    alto = min(bajo + 1, len(orden) - 1)
    return orden[bajo] + (orden[alto] - orden[bajo]) * (posicion - bajo)


def cola_deuda(razones_deuda_pib: list[float]) -> dict:
    """P50, P95 y su distancia sobre resultados hipotéticos de deuda/PIB.

    Es aritmética para entender los términos: no estima el Debt-at-Risk del FMI,
    que usa regresiones de cuantiles sobre un panel de países.
    """
    p50, p95 = percentil(razones_deuda_pib, 50), percentil(razones_deuda_pib, 95)
    return {"p50": p50, "p95": p95, "brecha": p95 - p50}


def evaluar_escenario(empresa: dict, escenario: dict) -> dict:
    """Aplica un escenario externo hipotético a una empresa ficticia.

    Montos en la moneda de la empresa; ventas, costos y flujo son mensuales; las
    tasas son anuales efectivas; el tipo de cambio es moneda local por US$. La
    deuda que vence se paga en la parte no renovada y la parte renovada pasa a
    cuotas desde la semana siguiente. Las líneas no comprometidas no se suman.
    """
    venta = empresa["ventas"] * (1 - escenario.get("caida_ventas", 0))
    actividad = 1 - escenario.get("caida_ventas", 0)
    importado = empresa.get("importaciones_usd", 0) * actividad * escenario.get("tc", 0)
    operacion = venta - venta * empresa["variable"] - importado - empresa["fijos"]

    vence = empresa.get("vencimiento", {"semana": 0, "monto": 0})
    renovado = vence["monto"] * escenario.get("renovacion", 1)
    sin_renovar = vence["monto"] - renovado
    nuevo = renovado + empresa.get("credito_nuevo", 0)
    tasa = tasa_mensual(escenario.get("tasa_anual", 0))
    cuota_nueva = cuota(nuevo, tasa, empresa["plazo_meses"]) if nuevo else 0.0
    servicio = cuota_nueva + empresa.get("servicio_actual", 0)
    flujo = operacion - servicio

    caja = empresa["caja"] + empresa.get("credito_nuevo", 0) - empresa.get("inversion", 0)
    semana_factor = 12 / 52
    cobros, pagos = [], []
    for semana in range(1, SEMANAS + 1):
        entra = venta * semana_factor
        if semana <= escenario.get("semanas_atraso_cobro", 0):
            entra *= 0.5
        sale = (venta - operacion) * semana_factor + empresa.get("servicio_actual", 0) * semana_factor
        if semana > vence["semana"]:
            sale += cuota_nueva * semana_factor
        if semana == vence["semana"]:
            sale += sin_renovar
        cobros.append(entra)
        pagos.append(sale)
    semanal = flujo_semanal(caja, cobros, pagos)

    caja_libre = caja - sin_renovar
    meses = None if flujo >= 0 else max(caja_libre, 0) / -flujo
    resultado = {
        "tasa_mensual": tasa,
        "cuota_nueva": cuota_nueva,
        "dscr": operacion / servicio if servicio > 0 else None,
        "flujo_mensual": flujo,
        "meses_supervivencia": meses,
        "saldo_minimo_13s": min(semanal["minimo"], caja),
        "semana_negativa": semanal["semana_negativa"],
        "saldo_semana_13": semanal["saldos"][-1],
        "margen_bruto": venta - venta * empresa["variable"] - importado,
    }
    if empresa.get("financistas"):
        resultado.update(concentracion(list(empresa["financistas"].values())))
    return resultado


def cargar_escenarios(ruta: str | Path) -> dict:
    """Lee el archivo de escenarios y exige fecha, moneda y supuestos escritos."""
    datos = json.loads(Path(ruta).read_text(encoding="utf-8"))
    for campo in ("fecha", "moneda", "unidades", "casos"):
        if not datos.get(campo):
            raise ValueError(f"al archivo de escenarios le falta «{campo}»")
    date.fromisoformat(datos["fecha"])
    for nombre, caso in datos["casos"].items():
        for clave, escenario in caso["escenarios"].items():
            if not escenario.get("supuesto"):
                raise ValueError(f"{nombre}/{clave}: escribe el supuesto del escenario")
    return datos


def tablero(datos: dict) -> dict:
    """Resultados por caso y escenario."""
    return {
        nombre: {clave: evaluar_escenario(caso["empresa"], e) for clave, e in caso["escenarios"].items()}
        for nombre, caso in datos["casos"].items()
    }


def formato_tablero(datos: dict) -> str:
    """Tablero ejecutivo en Markdown."""
    lineas = [f"Escenarios hipotéticos con fecha {datos['fecha']} · {datos['moneda']} · {datos['unidades']}"]
    for nombre, resultados in tablero(datos).items():
        lineas += ["", f"## {nombre}", "",
                   "| Escenario | Cuota nueva | DSCR | Flujo mensual | Meses | Mínimo 13 semanas | Semana negativa |",
                   "|---|---:|---:|---:|---:|---:|---:|"]
        for clave, r in resultados.items():
            dscr = "sin deuda" if r["dscr"] is None else f"{r['dscr']:.2f}"
            meses = "sin déficit" if r["meses_supervivencia"] is None else f"{r['meses_supervivencia']:.1f}"
            lineas.append(
                f"| {clave} | {pesos(r['cuota_nueva'])} | {dscr} | {pesos(r['flujo_mensual'])} | {meses} | "
                f"{pesos(r['saldo_minimo_13s'])} | {r['semana_negativa'] or 'ninguna'} |")
        primero = next(iter(resultados.values()))
        if "hhi" in primero:
            lineas.append(f"\nMayor financista {primero['mayor']:.0%} · HHI {primero['hhi']:.2f}")
    return "\n".join(lineas)


def pesos(valor: float) -> str:
    """Formato chileno: $1.234.567 (negativos con signo delante)."""
    signo = "-" if valor < 0 else ""
    return f"{signo}${abs(round(valor)):,}".replace(",", ".")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="orden", required=True)
    sub.add_parser("casos")
    p = sub.add_parser("capacidad")
    p.add_argument("--flujo", type=float, required=True)
    p.add_argument("--servicio", type=float, required=True)
    p = sub.add_parser("tasas")
    p.add_argument("--monto", type=float, required=True)
    p.add_argument("--plazo", type=int, required=True)
    p.add_argument("--tasas", type=float, nargs="+", required=True)
    p = sub.add_parser("cambiario")
    p.add_argument("--usd", type=float, required=True)
    p.add_argument("--venta", type=float, required=True)
    p.add_argument("--otros", type=float, default=0)
    p.add_argument("--tc", type=float, nargs="+", required=True)
    p = sub.add_parser("estres")
    for nombre in ("caja", "ventas", "variable", "fijos", "deuda"):
        p.add_argument(f"--{nombre}", type=float, required=True)
    for nombre in ("caida", "alza-costo", "alza-deuda"):
        p.add_argument(f"--{nombre}", type=float, default=0)
    p = sub.add_parser("flujo")
    p.add_argument("--saldo", type=float, required=True)
    p.add_argument("--cobros", type=float, nargs="+", required=True)
    p.add_argument("--pagos", type=float, nargs="+", required=True)
    p = sub.add_parser("concentracion")
    p.add_argument("montos", type=float, nargs="+")
    p = sub.add_parser("convertir-tasa")
    p.add_argument("--anual", type=float, required=True)
    p = sub.add_parser("percentiles")
    p.add_argument("valores", type=float, nargs="+")
    p = sub.add_parser("escenario")
    p.add_argument("archivo")
    a = parser.parse_args(argv)

    if a.orden == "casos":
        for nombre, valores in casos().items():
            print(nombre)
            for clave, v in valores.items():
                print(f"  {clave}: {v:,.2f}" if v is not None else f"  {clave}: sin déficit")
    elif a.orden == "capacidad":
        print(f"Cobertura del servicio de la deuda: {cobertura_deuda(a.flujo, a.servicio):.2f} veces")
    elif a.orden == "tasas":
        for tasa in a.tasas:
            c = cuota(a.monto, tasa, a.plazo)
            print(f"Tasa mensual {tasa:.2%}: cuota {pesos(c)} · "
                  f"intereses totales {pesos(c * a.plazo - a.monto)}")
    elif a.orden == "cambiario":
        for tc in a.tc:
            r = cambiario(a.usd, a.venta, a.otros, tc)
            print(f"TC {tc:,.0f}: margen {pesos(r['margen'])} ({r['margen_pct']:.1%})")
        print(f"Tipo de cambio de equilibrio: {r['tc_equilibrio']:,.1f}")
    elif a.orden == "estres":
        r = estres(a.caja, a.ventas, a.variable, a.fijos, a.deuda,
                   a.caida, a.alza_costo, a.alza_deuda)
        meses = "sin déficit" if r["meses"] is None else f"{r['meses']:.1f} meses de caja"
        print(f"Flujo mensual: {pesos(r['flujo'])} · {meses}")
    elif a.orden == "flujo":
        r = flujo_semanal(a.saldo, a.cobros, a.pagos)
        for semana, saldo in enumerate(r["saldos"], 1):
            print(f"Semana {semana:2d}: {pesos(saldo)}")
        print(f"Saldo mínimo {pesos(r['minimo'])} · primera semana negativa: "
              f"{r['semana_negativa'] or 'ninguna'}")
    elif a.orden == "convertir-tasa":
        print(f"Anual efectiva {a.anual:.2%} = mensual {tasa_mensual(a.anual):.4%}")
    elif a.orden == "percentiles":
        r = cola_deuda(a.valores)
        print(f"P50 {r['p50']:.1f} · P95 {r['p95']:.1f} · P95-P50 {r['brecha']:.1f} puntos del PIB (hipotético)")
    elif a.orden == "escenario":
        print(formato_tablero(cargar_escenarios(a.archivo)))
    else:
        r = concentracion(a.montos)
        print(f"Mayor financista: {r['mayor']:.0%} · HHI: {r['hhi']:.2f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
