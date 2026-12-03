"""Renovación de créditos: sin doble conteo y con cifras publicadas reproducibles."""

import json
import sys
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "scripts"))

import herramientas_financieras as hf  # noqa: E402

DATOS = hf.cargar_renovacion(RAIZ / "templates/39_renovacion_credito.csv")
CASO = (RAIZ / "case-studies/26-renovacion-anual-de-credito.md").read_text(encoding="utf-8")


def tabla(nombre: str) -> list[dict]:
    return hf.tabla_credito(**DATOS[nombre]["args"])


class TablaTest(unittest.TestCase):
    def test_la_deuda_no_sube_y_la_caja_si_desaparece(self) -> None:
        filas = tabla("garantizada")
        self.assertEqual({f["deuda_final"] for f in filas}, {1_000_000})
        self.assertEqual([f["interes"] for f in filas[:4]], [60_000, 80_000, 100_000, 120_000])
        self.assertEqual([f["caja_final"] for f in filas], [120_000, 120_000, 100_000, 60_000, 20_000, -20_000])
        self.assertAlmostEqual(filas[4]["meses_supervivencia"], 6)

    def test_conservacion_sin_doble_conteo(self) -> None:
        for nombre, escenario in DATOS.items():
            args = escenario["args"]
            deuda, caja = args["deuda"], args["caja"]
            for f, flujo in zip(tabla(nombre), args["flujos"]):
                with self.subTest(escenario=nombre, anio=f["anio"]):
                    pagado = f["capital_pagado"]
                    self.assertAlmostEqual(f["deuda_final"], deuda - pagado)
                    entra = f["caja_final"] - (caja + flujo - f["interes"] - f["costos"] - pagado)
                    self.assertGreaterEqual(entra, -1e-6)
                    self.assertLessEqual(entra, args["venta_activos"] + args["aporte"] + 1e-6)
                    deuda, caja = f["deuda_final"], f["caja_final"]

    def test_otra_institucion_no_presta_mas_que_lo_no_renovado(self) -> None:
        filas = hf.tabla_credito(100, [0.1], [0], 0, [0.8], otra_monto=1000, otra_tasa=0.2)
        self.assertAlmostEqual(filas[0]["deuda_final"], 100)
        self.assertAlmostEqual(filas[0]["capital_pagado"], 0)

    def test_reestructuracion_paga_toda_la_deuda(self) -> None:
        filas = hf.tabla_credito(1000, [0.1] * 4, [0] * 4, 2000, reestructurar_en=1,
                                 plazo_reestructuracion=3, tasa_reestructuracion=0.1)
        self.assertAlmostEqual(filas[-1]["deuda_final"], 0)
        self.assertAlmostEqual(filas[1]["interes"] + filas[1]["capital_pagado"], hf.cuota(1000, 0.1, 3))

    def test_extremos(self) -> None:
        sin_deuda = hf.tabla_credito(0, [0.1], [10], 0)[0]
        self.assertIsNone(sin_deuda["dscr"])
        self.assertEqual(sin_deuda["alertas"], [])
        self.assertIn("no alcanza a pagar", hf.tabla_credito(100, [10], [0], 0)[0]["alertas"])
        for malo in (([0.1], [1, 2]), ([-0.1], [1])):
            with self.assertRaises(ValueError):
                hf.tabla_credito(100, malo[0], malo[1], 0)
        with self.assertRaises(ValueError):
            hf.tasa_empresa(0.06, 0.04, 2)

    def test_transmision_soberano_liquidacion_y_semanas(self) -> None:
        self.assertAlmostEqual(hf.tasa_empresa(0.06, 0.04, 0.5), 0.08)
        self.assertAlmostEqual(hf.tasa_empresa(0.06, 0.04, 0), 0.06)
        s = hf.soberano(**hf.SOBERANO)
        self.assertEqual([round(f["intereses"]) for f in s["filas"]], [306, 324, 354])
        self.assertEqual(s["anios_sin_acceso"], 2.5)
        r = hf.liquidacion([(120_000, 1), (250_000, 0.8), (300_000, 0.5), (600_000, 0.4)], 1_150_000)
        self.assertEqual((r["recuperable"], r["brecha"]), (710_000, 440_000))
        parcial = hf.trece_semanas(120_000, 90_000, 8, 80_000, 500_000)
        total = hf.trece_semanas(120_000, 90_000, 8, 80_000, 0)
        self.assertEqual((round(parcial["minimo"]), round(total["minimo"])), (-446_154, 53_846))

    def test_calendario(self) -> None:
        meses = hf.calendario(RAIZ / "templates/41_calendario_vencimientos.csv", 100_000, 50_000)
        self.assertEqual([round(m["caja"]) for m in meses], [107_500, 115_000, -17_500, -10_000])


class CasoTest(unittest.TestCase):
    def test_resumen_publicado_coincide(self) -> None:
        for nombre in DATOS:
            r = hf.resumen_renovacion(tabla(nombre))
            fila = next(x for x in CASO.splitlines() if f"(`{nombre}`)" in x)
            with self.subTest(escenario=nombre):
                self.assertIn(f"| {hf.miles(r['caja_minima'])} | {r['primer_anio_sin_caja'] or 'ninguno'} |", fila)

    def test_clases_con_bloque(self) -> None:
        clases = [e for f in (RAIZ / "manifests/classes").glob("*.json")
                  for e in json.loads(f.read_text(encoding="utf-8"))]
        self.assertEqual(len(clases), 336)
        self.assertEqual({e["n"] for e in clases if e.get("renovacion")},
                         {115, 123, 124, 125, 215, 253, 285, 287})


if __name__ == "__main__":
    unittest.main()
