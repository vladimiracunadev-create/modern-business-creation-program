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
  python scripts/herramientas_financieras.py renovacion templates/39_renovacion_credito.csv
  python scripts/herramientas_financieras.py renovacion templates/39_renovacion_credito.csv --detalle rechazada
  python scripts/herramientas_financieras.py vencimientos templates/41_calendario_vencimientos.csv --caja 100000
  python scripts/herramientas_financieras.py transmision --tasa 0.08 --spread 0.02 --traspaso 0.5
  python scripts/herramientas_financieras.py soberano
  python scripts/herramientas_financieras.py liquidacion --obligaciones 1150000 \\
      --activos 120000:1 250000:0.8 300000:0.5 600000:0.4
"""

from __future__ import annotations

import argparse
import csv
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


def flujo_operativo(ventas: float, variable: float, fijos: float) -> float:
    """Flujo anual disponible antes de intereses y capital."""
    return ventas * (1 - variable) - fijos


def tasa_empresa(tasa_actual: float, delta_spread: float, traspaso: float) -> float:
    """Tasa ofrecida bajo una hipótesis explícita: solo una fracción del spread llega a la empresa."""
    if not 0 <= traspaso <= 1:
        raise ValueError("el traspaso es una fracción entre 0 y 1")
    return tasa_actual + traspaso * delta_spread


def tabla_credito(deuda: float, tasas: list[float], flujos: list[float], caja: float,
                  renovaciones: list[float] | None = None, costo_renovacion: float = 0.0,
                  caja_minima: float = 0.0, otra_monto: float = 0.0, otra_tasa: float = 0.0,
                  venta_activos: float = 0.0, aporte: float = 0.0,
                  reestructurar_en: int = 0, plazo_reestructuracion: int = 0,
                  tasa_reestructuracion: float = 0.0) -> list[dict]:
    """Tabla anual de un crédito que vence cada año.

    Tasas anuales efectivas, montos en una sola moneda. `renovaciones[t]` es la
    fracción del capital que el acreedor renueva al final del año t. Otra
    institución, venta de activos y aporte solo actúan en el primer año en que la
    renovación no es completa, y nunca prestan más que el capital no renovado
    (así no se cuenta dos veces un préstamo refinanciado).
    """
    anios = len(tasas)
    renovaciones = renovaciones or [1.0] * anios
    if not len(flujos) == len(renovaciones) == anios or not anios:
        raise ValueError("tasas, flujos y renovaciones deben tener el mismo largo")
    if deuda < 0 or any(t < 0 for t in tasas) or any(not 0 <= r <= 1 for r in renovaciones):
        raise ValueError("deuda y tasas no negativas; renovación entre 0 y 1")
    principal, otro, cuota_anual = deuda, 0.0, 0.0
    apoyo_usado, restantes = False, 0
    filas = []
    for t in range(anios):
        inicial_caja = caja
        tasa_usada = tasa_reestructuracion if restantes else tasas[t]
        otro_vigente = otro
        interes = principal * tasa_usada + otro * otra_tasa
        costos = vence = renovado = nuevo_otro = pagado = activos = capital = 0.0
        if restantes:
            interes_principal = principal * tasa_reestructuracion
            vence = pagado = principal if restantes == 1 else min(principal, cuota_anual - interes_principal)
            principal -= pagado
            restantes -= 1
        else:
            vence = principal + otro
            if reestructurar_en == t + 1 and plazo_reestructuracion:
                # Aporte y venta de activos abonan capital antes de pactar las cuotas.
                activos = min(venta_activos, vence)
                capital = min(aporte, vence - activos)
                pagado = activos + capital
                principal, otro = vence - pagado, 0.0
                restantes = plazo_reestructuracion
                cuota_anual = cuota(principal, tasa_reestructuracion, plazo_reestructuracion)
                costos = principal * costo_renovacion
                vence = 0.0
            else:
                renovado = principal * renovaciones[t]
                sin_renovar = principal - renovado
                if sin_renovar > 0 and not apoyo_usado:
                    nuevo_otro = min(otra_monto, sin_renovar)
                    activos, capital = venta_activos, aporte
                    apoyo_usado = True
                pagado = sin_renovar - nuevo_otro
                # El crédito ya tomado en otra entidad se supone renovado cada año.
                costos = (renovado + nuevo_otro + otro_vigente) * costo_renovacion
                principal, otro = renovado, otro + nuevo_otro
        servicio = interes + costos + pagado
        caja = inicial_caja + flujos[t] - servicio + activos + capital
        operativo = flujos[t] - interes - costos
        alertas = []
        if caja < 0:
            alertas.append("no alcanza a pagar")
        elif caja < caja_minima:
            alertas.append("bajo la caja mínima")
        if servicio > 0 and flujos[t] < servicio:
            alertas.append("cobertura bajo 1")
        filas.append({
            "anio": t + 1,
            "tasa": tasa_usada,
            "interes": interes, "costos": costos, "vence": vence, "refinanciado": renovado + nuevo_otro + (otro_vigente if vence else 0),
            "capital_pagado": pagado, "deuda_final": principal + otro,
            "costo_financiero": interes + costos,
            "dscr": flujos[t] / servicio if servicio > 0 else None,
            "cobertura_sin_renovar": flujos[t] / (interes + vence) if interes + vence > 0 else None,
            "caja_final": caja,
            "capital_adicional": max(0.0, caja_minima - caja),
            "meses_supervivencia": max(caja, 0) / (-operativo / 12) if operativo < 0 else None,
            "alertas": alertas,
        })
    return filas


def _lista(texto: str) -> list[float]:
    return [float(x) for x in texto.split("|")]


def cargar_renovacion(ruta: str | Path) -> dict:
    """Lee la plantilla 39: una fila por escenario; las series anuales se separan con «|»."""
    salida = {}
    with open(ruta, encoding="utf-8", newline="") as archivo:
        for fila in csv.DictReader(archivo):
            if not fila["supuesto"].strip():
                raise ValueError(f"{fila['escenario']}: falta el supuesto escrito")
            tasas = _lista(fila["tasas"])
            numero = {k: float(fila[k] or 0) for k in (
                "deuda", "caja", "caja_minima", "variable", "fijos", "costo_renovacion", "otra_monto",
                "otra_tasa", "venta_activos", "aporte", "plazo_reestructuracion", "tasa_reestructuracion",
                "reestructurar_en")}
            ventas = _lista(fila["ventas"])
            salida[fila["escenario"]] = {
                "supuesto": fila["supuesto"], "moneda": fila["moneda"],
                "args": {
                    "deuda": numero["deuda"], "tasas": tasas, "caja": numero["caja"],
                    "flujos": [flujo_operativo(v, numero["variable"], numero["fijos"]) for v in ventas],
                    "renovaciones": _lista(fila["renovaciones"]),
                    "costo_renovacion": numero["costo_renovacion"], "caja_minima": numero["caja_minima"],
                    "otra_monto": numero["otra_monto"], "otra_tasa": numero["otra_tasa"],
                    "venta_activos": numero["venta_activos"], "aporte": numero["aporte"],
                    "reestructurar_en": int(numero["reestructurar_en"]),
                    "plazo_reestructuracion": int(numero["plazo_reestructuracion"]),
                    "tasa_reestructuracion": numero["tasa_reestructuracion"],
                },
            }
    return salida


def resumen_renovacion(filas: list[dict]) -> dict:
    negativa = next((f["anio"] for f in filas if f["caja_final"] < 0), None)
    return {
        "costo_financiero": sum(f["costo_financiero"] for f in filas),
        "caja_minima": min(f["caja_final"] for f in filas),
        "caja_final": filas[-1]["caja_final"],
        "deuda_final": filas[-1]["deuda_final"],
        "primer_anio_sin_caja": negativa,
        "capital_adicional": max(f["capital_adicional"] for f in filas),
    }


def trece_semanas(caja: float, flujo_anual: float, semana_vencimiento: int,
                  interes: float, capital_no_renovado: float) -> dict:
    """Flujo de 13 semanas alrededor de un vencimiento: operación pareja y pago en una semana."""
    if not 1 <= semana_vencimiento <= SEMANAS:
        raise ValueError("la semana de vencimiento va de 1 a 13")
    semanal = flujo_anual / 52
    cobros = [max(semanal, 0)] * SEMANAS
    pagos = [max(-semanal, 0)] * SEMANAS
    pagos[semana_vencimiento - 1] += interes + capital_no_renovado
    return flujo_semanal(caja, cobros, pagos)


def liquidacion(activos: list[tuple[float, float]], obligaciones: float) -> dict:
    """Cuánto cubren los activos al valor recuperable: (valor libro, fracción recuperable).

    Es una señal para pedir asesoría, no una declaración de insolvencia: no ordena
    preferencias ni calcula costos del procedimiento.
    """
    recuperable = sum(valor * fraccion for valor, fraccion in activos)
    return {"recuperable": recuperable, "brecha": max(0.0, obligaciones - recuperable),
            "cobertura": recuperable / obligaciones if obligaciones > 0 else None}


def calendario(ruta: str | Path, caja: float, caja_minima: float = 0.0) -> list[dict]:
    """Calendario de vencimientos (plantilla 41) con saldo tras cada mes."""
    meses: dict[str, dict] = {}
    with open(ruta, encoding="utf-8", newline="") as archivo:
        for fila in csv.DictReader(archivo):
            m = meses.setdefault(fila["mes"], {"mes": fila["mes"], "flujo": 0.0, "intereses": 0.0,
                                               "capital": 0.0, "renovado": 0.0})
            m["flujo"] += float(fila["flujo_disponible"] or 0)
            m["intereses"] += float(fila["intereses"] or 0)
            capital = float(fila["capital_que_vence"] or 0)
            m["capital"] += capital
            m["renovado"] += capital * float(fila["renovacion_supuesta"] or 0)
    salida = []
    for m in sorted(meses.values(), key=lambda x: x["mes"]):
        caja += m["flujo"] - m["intereses"] - m["capital"] + m["renovado"]
        salida.append(dict(m, caja=caja, alerta=caja < caja_minima))
    return salida


SOBERANO = {"deuda": 6000.0, "vence_por_anio": 600.0, "cupon": 0.05, "referencia": 0.04,
            "spreads": [0.02, 0.04, 0.06], "reservas": 1500.0}


def soberano(deuda: float, vence_por_anio: float, cupon: float, referencia: float,
             spreads: list[float], reservas: float) -> dict:
    """Estado ficticio en millones de US$: solo lo que se refinancia toma la tasa nueva."""
    costo, nuevos, filas = deuda * cupon, 0.0, []
    for anio, spread in enumerate(spreads, 1):
        tasa = referencia + spread
        # El cupón pactado de lo no vencido no cambia; cada tramo nuevo fija el suyo.
        nuevos += vence_por_anio
        costo += vence_por_anio * (tasa - cupon)
        filas.append({"anio": anio, "spread": spread, "tasa_nueva": tasa, "refinanciado": vence_por_anio,
                      "intereses": costo, "deuda": deuda})
    return {"filas": filas, "anios_sin_acceso": reservas / vence_por_anio}


def miles(valor: float) -> str:
    return f"{round(valor):,}".replace(",", ".")


def formato_renovacion(datos: dict, detalle: str | None = None) -> str:
    if detalle:
        if detalle not in datos:
            raise ValueError(f"no existe el escenario «{detalle}»: {', '.join(datos)}")
        e = datos[detalle]
        lineas = [f"{detalle}: {e['supuesto']} ({e['moneda']})",
                  "| Año | Tasa | Interés | Costos | Vence | Refinanciado | DSCR | Caja final | Falta | Meses | Alertas |",
                  "|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|"]
        for f in tabla_credito(**e["args"]):
            dscr = "-" if f["dscr"] is None else f"{f['dscr']:.2f}"
            lineas.append(
                f"| {f['anio']} | {f['tasa']:.0%} | {miles(f['interes'])} | {miles(f['costos'])} | "
                f"{miles(f['vence'])} | {miles(f['refinanciado'])} | {dscr} | {miles(f['caja_final'])} | "
                f"{miles(f['capital_adicional'])} | "
                f"{'-' if f['meses_supervivencia'] is None else format(f['meses_supervivencia'], '.1f')} | {'; '.join(f['alertas']) or '-'} |")
        return "\n".join(lineas)
    lineas = ["| Escenario | Costo financiero | Caja mínima | Caja final | Deuda final | Primer año sin caja |",
              "|---|---:|---:|---:|---:|---:|"]
    for nombre, e in datos.items():
        r = resumen_renovacion(tabla_credito(**e["args"]))
        lineas.append(f"| {nombre} | {miles(r['costo_financiero'])} | {miles(r['caja_minima'])} | "
                      f"{miles(r['caja_final'])} | {miles(r['deuda_final'])} | "
                      f"{r['primer_anio_sin_caja'] or 'ninguno'} |")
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
    p = sub.add_parser("renovacion")
    p.add_argument("archivo")
    p.add_argument("--detalle")
    p = sub.add_parser("vencimientos")
    p.add_argument("archivo")
    p.add_argument("--caja", type=float, required=True)
    p.add_argument("--minima", type=float, default=0)
    p = sub.add_parser("liquidacion")
    p.add_argument("--obligaciones", type=float, required=True)
    p.add_argument("--activos", nargs="+", required=True, help="valor:fracción recuperable")
    p = sub.add_parser("transmision")
    for nombre in ("tasa", "spread", "traspaso"):
        p.add_argument(f"--{nombre}", type=float, required=True)
    sub.add_parser("soberano")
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
    elif a.orden == "renovacion":
        print(formato_renovacion(cargar_renovacion(a.archivo), a.detalle))
    elif a.orden == "vencimientos":
        for m in calendario(a.archivo, a.caja, a.minima):
            print(f"{m['mes']}: vence {miles(m['capital'])} · renovado {miles(m['renovado'])} · "
                  f"intereses {miles(m['intereses'])} · caja {miles(m['caja'])}{' · ALERTA' if m['alerta'] else ''}")
    elif a.orden == "liquidacion":
        r = liquidacion([tuple(map(float, x.split(":"))) for x in a.activos], a.obligaciones)
        print(f"Recuperable {miles(r['recuperable'])} · brecha {miles(r['brecha'])} · cobertura {r['cobertura']:.0%}")
    elif a.orden == "transmision":
        print(f"Tasa ofrecida supuesta: {tasa_empresa(a.tasa, a.spread, a.traspaso):.2%} "
              f"(traspaso {a.traspaso:.0%}, hipótesis)")
    elif a.orden == "soberano":
        r = soberano(**SOBERANO)
        print("Estado ficticio, millones de US$")
        for f in r["filas"]:
            print(f"Año {f['anio']}: spread {f['spread']:.0%} · tasa nueva {f['tasa_nueva']:.0%} · "
                  f"refinancia {miles(f['refinanciado'])} · intereses {miles(f['intereses'])}")
        print(f"Sin acceso al crédito, las reservas cubren {r['anios_sin_acceso']:.1f} años de vencimientos")
    elif a.orden == "escenario":
        print(formato_tablero(cargar_escenarios(a.archivo)))
    else:
        r = concentracion(a.montos)
        print(f"Mayor financista: {r['mayor']:.0%} · HHI: {r['hhi']:.2f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
