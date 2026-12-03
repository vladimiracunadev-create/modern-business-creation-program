"""Las cifras de los casos macrofinancieros y el bloque de clases son verificables."""

import json
import re
import sys
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "scripts"))

import herramientas_financieras as hf  # noqa: E402

CASO = (RAIZ / "case-studies/24-riesgo-macrofinanciero-siete-casos.md").read_text(encoding="utf-8")
CLASES = {44, 55, 115, 123, 124, 125, 126, 213, 215, 220, 224,
          248, 253, 281, 282, 285, 286, 287, 294, 329, 335}


class HerramientasTest(unittest.TestCase):
    def test_formulas(self) -> None:
        self.assertAlmostEqual(hf.cuota(1200, 0, 12), 100)
        # La cuota calculada amortiza exactamente la deuda.
        saldo, c = 60e6, hf.cuota(60e6, 0.016, 36)
        for _ in range(36):
            saldo = saldo * 1.016 - c
        self.assertAlmostEqual(saldo, 0, delta=1)
        self.assertEqual(hf.concentracion([5])["hhi"], 1)
        self.assertIsNone(hf.estres(10, 100, 0.5, 10, 0)["meses"])
        with self.assertRaises(ValueError):
            hf.flujo_semanal(0, [1], [])

    def test_cifras_publicadas_coinciden_con_la_herramienta(self) -> None:
        r = list(hf.casos().values())
        esperadas = [
            hf.pesos(r[0]["cuota_antes"]), hf.pesos(r[0]["cuota_despues"]),
            hf.pesos(round(r[0]["cuota_despues"]) - round(r[0]["cuota_antes"])), f"{r[0]['dscr_despues']:.2f}".replace(".", ","),
            f"{r[1]['meses_ajuste']:.1f}".replace(".", ","),
            hf.pesos(r[2]["margen_1080"]), hf.pesos(r[2]["tc_equilibrio"]),
            "−" + hf.pesos(-r[3]["flujo_crisis"]),
            f"{r[4]['hhi_diversificado']:.2f}".replace(".", ","),
            "−" + hf.pesos(-r[5]["flujo_expandir"]),
            "−" + hf.pesos(-r[6]["saldo_minimo"]),
            hf.pesos(r[6]["saldo_minimo_con_plan"]), hf.pesos(r[6]["saldo_final_con_plan"]),
        ]
        for cifra in esperadas:
            with self.subTest(cifra=cifra):
                self.assertIn(cifra, CASO)

    def test_cada_caso_trae_sus_elementos(self) -> None:
        casos = re.split(r"^## Caso \d", CASO, flags=re.M)[1:]
        self.assertEqual(len(casos), 7)
        for texto in casos:
            for parte in ("Antecedentes", "Variables económicas", "Estados financieros",
                          "Supuestos", "Cálculos", "Alternativas", "Riesgos", "Decisión",
                          "Consecuencias", "Seguimiento", "Evaluación"):
                self.assertIn(f"**{parte}", texto)


class EntornoTest(unittest.TestCase):
    def test_bloques_integrados_sin_crear_clases(self) -> None:
        clases = {}
        for archivo in (RAIZ / "manifests/classes").glob("*.json"):
            for e in json.loads(archivo.read_text(encoding="utf-8")):
                clases[e["n"]] = e
        self.assertEqual(len(clases), 336)
        self.assertEqual({n for n, e in clases.items() if e.get("entorno")}, CLASES)
        guia = (RAIZ / "docs/23_RIESGO_MACROFINANCIERO.md").read_text(encoding="utf-8")

        def anclas(texto):
            return {re.sub(r"\s", "-", re.sub(r"[^\w\s-]", "", h.strip().lower()))
                    for h in re.findall(r"^## (.+)$", texto, flags=re.M)}

        for n in CLASES:
            b = clases[n]["entorno"]
            with self.subTest(clase=n):
                self.assertIn(b["ancla"], anclas(guia))
                self.assertIn(b["caso"]["ancla"], anclas(CASO))
                self.assertTrue((RAIZ / b["plantilla"]["ruta"]).exists())
                self.assertEqual(len(b["niveles"]), 3)
                self.assertGreaterEqual(len(b["alternativas"]), 3)


if __name__ == "__main__":
    unittest.main()
