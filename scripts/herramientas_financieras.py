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
"""

from __future__ import annotations

import argparse
import sys


def cuota(monto: float, tasa_mensual: float, meses: int) -> float:
    """Cuota fija (sistema francés): M·i / (1 − (1+i)^−n)."""
    if meses <= 0:
        raise ValueError("el plazo debe ser positivo")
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
    else:
        r = concentracion(a.montos)
        print(f"Mayor financista: {r['mayor']:.0%} · HHI: {r['hhi']:.2f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
