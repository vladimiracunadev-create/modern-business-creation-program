"""Debt-at-Risk: cálculos, casos publicados y bloques de clase."""

import json
import re
import sys
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "scripts"))

import herramientas_financieras as hf  # noqa: E402

ESCENARIOS = RAIZ / "templates/38_escenario_deuda_publica.json"
CASOS = (RAIZ / "case-studies/25-deuda-publica-tres-situaciones.md").read_text(encoding="utf-8")
EMPRESA = {"caja": 100, "ventas": 100, "variable": 0.5, "fijos": 10, "plazo_meses": 12}


def cl(valor: float) -> str:
    return hf.pesos(valor).replace("-", "−")


class CalculoTest(unittest.TestCase):
    def test_tasa_anual_no_es_mensual_por_doce(self) -> None:
        i = hf.tasa_mensual(0.12)
        self.assertAlmostEqual((1 + i) ** 12, 1.12)
        self.assertLess(i, 0.01)
        self.assertEqual(hf.tasa_mensual(0), 0)

    def test_extremos(self) -> None:
        sin_deuda = hf.evaluar_escenario(EMPRESA, {})
        self.assertIsNone(sin_deuda["dscr"])
        self.assertIsNone(sin_deuda["meses_supervivencia"])
        perdida = hf.evaluar_escenario(EMPRESA, {"caida_ventas": 1})
        self.assertAlmostEqual(perdida["meses_supervivencia"], 10)
        self.assertGreater(hf.cuota(100, hf.tasa_mensual(10), 12), 20)
        for malo in ((100, -0.1, 12), (-1, 0.1, 12), (100, 0.1, 0)):
            with self.assertRaises(ValueError):
                hf.cuota(*malo)

    def test_linea_no_comprometida_no_cuenta(self) -> None:
        con_linea = dict(EMPRESA, lineas_no_comprometidas=10**9)
        escenario = {"caida_ventas": 0.9}
        self.assertEqual(hf.evaluar_escenario(con_linea, escenario), hf.evaluar_escenario(EMPRESA, escenario))

    def test_vencimiento_no_renovado_sale_de_caja(self) -> None:
        empresa = dict(EMPRESA, vencimiento={"semana": 2, "monto": 1000})
        r = hf.evaluar_escenario(empresa, {"renovacion": 0})
        self.assertEqual(r["semana_negativa"], 2)
        self.assertEqual(r["cuota_nueva"], 0)

    def test_percentiles(self) -> None:
        r = hf.cola_deuda([58, 59, 60, 61, 62, 63, 64, 66, 69, 75, 82])
        self.assertEqual((r["p50"], r["p95"], r["brecha"]), (63, 78.5, 15.5))
        with self.assertRaises(ValueError):
            hf.percentil([], 50)


class CasosTest(unittest.TestCase):
    def test_archivo_declara_fecha_unidades_y_supuestos(self) -> None:
        datos = hf.cargar_escenarios(ESCENARIOS)
        self.assertEqual(len(datos["casos"]), 4)
        self.assertIn("ficticios", datos["advertencia"])

    def test_cifras_publicadas_coinciden(self) -> None:
        r = hf.tablero(hf.cargar_escenarios(ESCENARIOS))
        a, b = r["A. Crédito por renovar"], r["B. Importadora"]
        cifras = []
        for e in a.values():
            cifras += [cl(e["cuota_nueva"]), f"{e['dscr']:.2f}".replace(".", ","), cl(e["saldo_minimo_13s"])]
        for e in b.values():
            cifras += [cl(e["margen_bruto"]), f"{e['dscr']:.2f}".replace(".", ",").replace("-", "−"),
                       cl(e["saldo_minimo_13s"])]
        for nombre in ("C1. Tecnológica que expande con deuda", "C2. Tecnológica que conserva liquidez"):
            for e in r[nombre].values():
                cifras += [cl(e["flujo_mensual"]), f"{e['meses_supervivencia']:.1f}".replace(".", ",")]
        for cifra in cifras:
            with self.subTest(cifra=cifra):
                self.assertIn(cifra, CASOS)

    def test_bloques_de_clase_apuntan_a_anclas_reales(self) -> None:
        anclas = {re.sub(r"\s", "-", re.sub(r"[^\w\s-]", "", h.strip().lower()))
                  for h in re.findall(r"^## (.+)$", CASOS, flags=re.M)}
        clases = [e for f in (RAIZ / "manifests/classes").glob("*.json")
                  for e in json.loads(f.read_text(encoding="utf-8"))]
        con_bloque = [e for e in clases if e.get("deuda_publica")]
        self.assertEqual(len(clases), 336)
        self.assertEqual({e["n"] for e in con_bloque}, {44, 55, 123, 124, 125, 215, 248, 253, 285})
        for e in con_bloque:
            self.assertIn(e["deuda_publica"]["ancla"], anclas)
            self.assertIn("IMF_DAR", e["fuentes_extra"])


if __name__ == "__main__":
    unittest.main()
