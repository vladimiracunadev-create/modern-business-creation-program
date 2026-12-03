#!/usr/bin/env python3
"""Genera el currículo completo a partir de los manifiestos.

Fuentes de verdad:
  manifests/curriculum.json        -> qué clases existen y cómo se llaman
  manifests/part_packs.json        -> marco normativo y riesgos por parte (24)
  manifests/part_content.json      -> narrativa, diagrama y lecturas por parte (24)
  manifests/classes/*.json         -> contenido operativo por clase (336)
  manifests/pedagogia/*.json       -> propósito, desarrollo y preguntas por clase (336)
  sources/bibliography.json        -> registro de fuentes: localizador, uso y fecha por fuente

Salida:
  curriculum/part-NN-<slug>/class-NN-<slug>/README.md
  curriculum/part-NN-<slug>/README.md
  CURRICULUM.md
  docs/19_GLOSSARY.md

Uso:
  python scripts/generar_clases.py            # escribe
  python scripts/generar_clases.py --check    # falla si algo está desactualizado
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
MANIFESTS = RAIZ / "manifests"
CURRICULUM = RAIZ / "curriculum"

FECHA_BASE = "07-08-2026"

# Reemplazos previos a la normalización Unicode: la descomposición NFKD no
# separa estos caracteres, así que hay que mapearlos a mano o desaparecen.
TRANSLITERACION = {"ñ": "n", "Ñ": "n", "ü": "u", "Ü": "u"}


from svg_modelos import dibujar  # noqa: E402  (módulo hermano)


def slug(texto: str) -> str:
    """Convierte un título a slug ASCII estable, igual al usado en el repo."""
    for origen, destino in TRANSLITERACION.items():
        texto = texto.replace(origen, destino)
    texto = unicodedata.normalize("NFKD", texto)
    texto = "".join(c for c in texto if not unicodedata.combining(c))
    salida = []
    for caracter in texto.lower():
        if caracter.isalnum():
            salida.append(caracter)
        elif salida and salida[-1] != "-":
            salida.append("-")
    return "".join(salida).strip("-")


def etiqueta(texto: str, ancho: int = 34) -> str:
    """Prepara un texto para usarlo como etiqueta de nodo mermaid.

    Mermaid rompe con comillas dobles dentro de una etiqueta entrecomillada y no
    corta líneas solo, así que aquí se sustituyen las comillas y se inserta el
    salto explícito `<br/>` cada `ancho` caracteres aproximados.
    """
    texto = texto.replace('"', "'").replace("\n", " ").strip()
    palabras, lineas, actual = texto.split(), [], ""
    for palabra in palabras:
        if len(actual) + len(palabra) + 1 > ancho and actual:
            lineas.append(actual)
            actual = palabra
        else:
            actual = f"{actual} {palabra}".strip()
    if actual:
        lineas.append(actual)
    return "<br/>".join(lineas)


def cargar_json(ruta: Path):
    return json.loads(ruta.read_text(encoding="utf-8"))


def cargar_carpeta(carpeta: Path, clave: str = "n") -> dict:
    datos = {}
    for archivo in sorted(carpeta.glob("*.json")):
        for entrada in cargar_json(archivo):
            datos[entrada[clave]] = entrada
    return datos


def cargar_datos():
    curriculo = cargar_json(MANIFESTS / "curriculum.json")
    packs = {p["part"]: p for p in cargar_json(MANIFESTS / "part_packs.json")}
    for extra in cargar_json(MANIFESTS / "part_content.json"):
        packs[extra["part"]].update(extra)
    registro = cargar_json(RAIZ / "sources" / "bibliography.json")
    fuentes = {f["manifest_id"]: f for f in registro["entries"]}
    etapas = cargar_json(MANIFESTS / "etapas.json")

    especificas = cargar_carpeta(MANIFESTS / "classes")
    pedagogia = cargar_carpeta(MANIFESTS / "pedagogia")
    for numero, entrada in pedagogia.items():
        if numero in especificas:
            especificas[numero].update(entrada)

    # Modelos mentales por clase (SVG): opcionales; la clase sin visual conserva su diagrama.
    carpeta_visuales = MANIFESTS / "visuales"
    if carpeta_visuales.exists():
        for numero, entrada in cargar_carpeta(carpeta_visuales).items():
            if numero in especificas:
                especificas[numero]["visual"] = entrada

    faltantes = [
        c["global_class"] for c in curriculo
        if c["global_class"] not in especificas or "proposito" not in especificas[c["global_class"]]
    ]
    if faltantes:
        raise SystemExit(f"ERROR: sin contenido completo las clases {faltantes[:10]}")
    cubiertas = [p for e in etapas for p in e["partes"]]
    if sorted(cubiertas) != sorted(packs):
        raise SystemExit("ERROR: las etapas no cubren exactamente las 24 partes")
    return curriculo, packs, fuentes, especificas, etapas


def ruta_parte(parte: int, titulo: str) -> Path:
    return CURRICULUM / f"part-{parte:02d}-{slug(titulo)}"


def ruta_clase(clase: dict) -> Path:
    carpeta = ruta_parte(clase["part"], clase["part_title"])
    return carpeta / f"class-{clase['class']:02d}-{slug(clase['title'])}"


# Guía y caso a los que enlaza todo bloque «Protección del conocimiento».
GUIA_PROTECCION = "docs/21_INTELIGENCIA_ECONOMICA_Y_PROTECCION_DEL_CONOCIMIENTO.md"
CASO_PROTECCION = "case-studies/22-nvidia-sospecha-de-espionaje-y-proteccion-del-conocimiento.md"

# Formatos pedagógicos del ejemplo de un modelo mental: cada clase elige el que mejor
# enseña su idea, de modo que el recorrido no repita siempre la misma estructura.
FORMATOS_EJEMPLO = {
    "caso": "Caso trabajado",
    "numerico": "Los números, paso a paso",
    "dialogo": "Una conversación que enseña",
    "error": "Un error y su corrección",
    "antes_despues": "Antes y después",
    "decision": "Cómo se decide, paso a paso",
    "simulacion": "Pruébalo tú: mini simulación",
}
ETIQUETAS_ANALOGIA = ("Una analogía", "Piénsalo así", "Para recordarlo", "Una imagen cotidiana")
ETIQUETAS_LECTURA = ("Cómo leerlo", "Qué mirar primero", "Lectura guiada")

# Guía y expediente de casos a los que enlaza todo bloque «Reputación y confianza».
GUIA_REPUTACION = "docs/22_REPUTACION_CRISIS_Y_CONFIANZA.md"
CASOS_REPUTACION = "case-studies/23-reputacion-y-crisis-siete-casos.md"

# Guía y casos a los que enlaza todo bloque «Entorno macrofinanciero».
GUIA_ENTORNO = "docs/23_RIESGO_MACROFINANCIERO.md"
CASOS_ENTORNO = "case-studies/24-riesgo-macrofinanciero-siete-casos.md"

# Fuentes primarias que respaldan todo bloque «Actualización normativa».
FUENTES_LEY_21850 = ["LEY_21850_DO", "LEY_21850_BCN"]


def fuentes_de_clase(spec: dict, pack: dict) -> list[str]:
    """Resuelve qué fuentes cita una clase: las propias o el trío de su parte.

    Vive aquí y no duplicada en el verificador porque es la regla que decide el
    `used_in` del registro: si las dos copias divergieran, el registro diría que
    una fuente se usa donde ya no se usa.
    """
    base = list(spec.get("fuentes") or pack["fuentes"][:3])
    if spec.get("actualizacion"):
        base += [i for i in FUENTES_LEY_21850 if i not in base]
    base += [i for i in spec.get("fuentes_extra", []) if i not in base]
    for apoyo in (spec.get("visual") or {}).get("fundamento", []):
        if apoyo["fuente"] not in base:
            base.append(apoyo["fuente"])
    return base


def bloque_fuentes(ids: list[str], fuentes: dict, decision: str | None = None) -> str:
    """Renderiza las fuentes explicando qué dicen, cómo leerlas y para qué sirven aquí.

    Enlazar una fuente sin explicarla obliga a quien estudia a descubrir por su
    cuenta qué parte del sitio importa; por eso cada entrada trae el contenido y
    la instrucción de lectura. Cuando la clase aporta su decisión se declara
    además el uso concreto que esa clase hace de la fuente: dos clases que citan
    la misma obra rara vez la citan para lo mismo.

    La fecha mostrada es la de la fuente (`accessed` en el registro) y no una
    fecha global del programa: cada organismo se revalida por separado.
    """
    bloques = []
    for identificador in ids:
        fuente = fuentes.get(identificador)
        if fuente is None:
            raise SystemExit(f"ERROR: fuente desconocida '{identificador}'")
        uso = (
            f"\n- *Uso en esta clase:* aporta el marco de «{fuente['title']}» "
            f"para {decision}."
            if decision
            else ""
        )
        bloques.append(
            f"**{fuente['authority']} — {fuente['title']}**  \n"
            f"<{fuente['locator']}> · verificado {fuente['accessed']}\n\n"
            f"- *Qué contiene:* {fuente['que_contiene']}\n"
            f"- *Cómo leerla:* {fuente['como_leerla']}"
            f"{uso}"
        )
    return "\n\n".join(bloques)


def render_entorno(e: dict | None) -> str:
    """Bloque opcional: cómo el entorno económico y financiero afecta la materia."""
    if not e:
        return ""
    micro, pyme, grande = e["niveles"]
    indicadores = "\n".join(f"| {n} | `{f}` | {v} |" for n, f, v in e["indicadores"])
    alternativas = "\n".join(f"| {a} | {r} |" for a, r in e["alternativas"])
    terminos = "\n".join(f"- **{t}:** {d}." for t, d in e["terminos"])
    caso, plantilla = e["caso"], e["plantilla"]
    return f"""## 🌐 Entorno macrofinanciero: {e['titulo']}

[Guía de riesgo macrofinanciero](../../../{GUIA_ENTORNO}#{e['ancla']}) · estado `GUIA-PRACTICA`; tasas,
tipos de cambio y programas son `DINAMICO`.

- **Qué ocurre:** {e['que_ocurre']}
- **Por qué ocurre:** {e['por_que']}
- **Cómo afecta a la empresa:** {e['afecta']}

| Indicador | Cálculo | Variables y condiciones |
|---|---|---|
{indicadores}

**Ejemplo con cifras ficticias:** {e['ejemplo']}

| Alternativa | Riesgo que introduce |
|---|---|
{alternativas}

- **Información que falta para decidir:** {e['falta']}
- **Cómo documentar la decisión:** {e['documentar']}
- **Cómo evaluar el resultado:** {e['evaluar']}

| Nivel | Qué se espera |
|---|---|
| **Inicial** | {micro} |
| **Intermedio** | {pyme} |
| **Profesional** | {grande} |

**Actividad:** {e['actividad']}

**Caso sintético:** [caso {caso['numero']} de riesgo macrofinanciero](../../../{CASOS_ENTORNO}#{caso['ancla']}).
{caso['lente']}

**Plantilla:** [{plantilla['nombre']}](../../../{plantilla['ruta']})

{terminos}

*Las simulaciones no son predicciones ni recomendaciones universales.*

"""


def render_deuda_publica(d: dict | None) -> str:
    """Bloque opcional: cómo leer el riesgo de deuda pública en esta materia."""
    if not d:
        return ""
    return f"""## 🏛️ Deuda pública y Debt-at-Risk

{d['lente']}

**Actividad:** {d['actividad']}

[Guía](../../../docs/24_DEUDA_PUBLICA_DEBT_AT_RISK.md) ·
[situación {d['caso']}](../../../case-studies/25-deuda-publica-tres-situaciones.md#{d['ancla']}).
Los escenarios son ficticios: una variación de la deuda pública no fija la tasa de tu crédito.

"""


def render_renovacion(d: dict | None) -> str:
    """Bloque opcional: renovación de créditos y supervivencia."""
    if not d:
        return ""
    return f"""## 🔁 Renovación de créditos

{d['lente']}

- **Fórmula:** `{d['formula']}`
- **Ejercicio:** {d['ejercicio']}
- **Error frecuente:** {d['error']}

[Guía](../../../docs/25_RENOVACION_DE_CREDITOS.md) ·
[caso resuelto](../../../case-studies/26-renovacion-anual-de-credito.md) ·
[rúbrica](../../../docs/25_RENOVACION_DE_CREDITOS.md#9-ejercicios-y-rúbrica). Cifras ficticias; toda
respuesta se justifica con números.

"""


def diagrama_clase(clase: dict, spec: dict) -> str:
    """Construye el diagrama de razonamiento propio de la clase.

    No es decorativo: los nodos salen de los cuatro conceptos, la decisión y el
    entregable de esta clase concreta, así que dos clases nunca producen el mismo
    diagrama.
    """
    conceptos = [c[0] for c in spec["conceptos"]]
    nodos = "\n".join(
        f'    C --> A{i}["{etiqueta(termino, 26)}"]' for i, termino in enumerate(conceptos, 1)
    )
    union = " & ".join(f"A{i}" for i in range(1, len(conceptos) + 1))
    return f"""```mermaid
flowchart TB
    C["Contexto del caso<br/>actividad · escala · comuna"]
{nodos}
    {union} --> D{{{{"{etiqueta(spec['decision'], 30)}"}}}}
    D --> E["Entregable<br/>{etiqueta(spec['entregable'], 30)}"]
    E --> V{{"¿Cumple el criterio<br/>de aceptación?"}}
    V -->|sí| S["Evidencia archivada<br/>y clase siguiente"]
    V -->|no| C
```"""


def render_clase(clase: dict, pack: dict, spec: dict, fuentes: dict,
                 anterior: dict | None, siguiente: dict | None) -> str:
    numero = clase["global_class"]
    total_parte = pack["_total_clases"]
    ids_fuentes = fuentes_de_clase(spec, pack)
    actualizacion = spec.get("actualizacion")

    conceptos = "\n".join(
        f"| **{termino}** | {definicion.capitalize()}. |" for termino, definicion in spec["conceptos"]
    )
    marco = "\n".join(f"- {item}" for item in pack["marco"])
    errores_clase = "\n".join(f"- {e.capitalize()}." for e in spec["errores"])
    errores_parte = "\n".join(f"- {e.capitalize()}." for e in pack["riesgos"][:2])
    criterios = "\n".join(f"- [ ] {c}" for c in spec["criterios"])
    preguntas = "\n".join(f"{i}. {p}" for i, p in enumerate(spec["preguntas"], 1))
    profesionales = ", ".join(pack["profesionales"])
    autoridades = ", ".join(pack["autoridades"])
    caso = spec.get("caso_aplicado")
    bloque_caso = ""
    if caso:
        bloque_caso = f"""## 🔬 Caso aplicado: MEDVi

[{caso['titulo']}](../../../{caso['ruta']}#{caso['ancla']})

**Lente para esta clase:** {caso['lente']}

El expediente separa hechos verificados, cifras reportadas, alegaciones periodísticas,
actuaciones regulatorias, respuesta de la empresa e interpretación pedagógica. No uses una
categoría como prueba automática de otra.

"""

    bloque_actualizacion = ""
    if actualizacion:
        bloque_actualizacion = f"""## 🆕 Actualización normativa: Ley 21.850

[Guía de actualización, {actualizacion['seccion']}](../../../docs/20_LEY_21850_RECONSTRUCCION_NACIONAL.md#{actualizacion['ancla']})

**Lente para esta clase:** {actualizacion['lente']}

**Estado:** {actualizacion['estado']} Texto leído en el Diario Oficial del 17-10-2026; lo que
dependa de circulares, resoluciones o decretos aún no verificados queda marcado como pendiente.

"""

    bloque_proteccion = ""
    proteccion = spec.get("proteccion")
    if proteccion:
        micro, pyme, grande = proteccion["niveles"]
        terminos = " · ".join(f"{es} (*{en}*)" for es, en in proteccion["terminos"])
        caso_nvidia = ""
        if proteccion.get("caso"):
            caso_nvidia = (
                "\n**Caso en desarrollo:** "
                "[NVIDIA: sospecha de espionaje y protección del conocimiento]"
                f"(../../../{CASO_PROTECCION}#{proteccion['caso']['ancla']}). "
                f"{proteccion['caso']['lente']} Es una investigación **no concluida**: "
                "separa lo oficial, lo alegado y lo desconocido.\n"
            )
        bloque_proteccion = f"""## 🛡️ Protección del conocimiento: {proteccion['titulo']}

[Guía de inteligencia económica y protección del conocimiento, sección {proteccion['seccion']}](../../../{GUIA_PROTECCION}#{proteccion['ancla']})

**Lente para esta clase:** {proteccion['lente']}

| Nivel | Medida proporcionada |
|---|---|
| **Emprendedor o microempresa** | {micro} |
| **Pyme** | {pyme} |
| **Gran empresa o multinacional** | {grande} |

**Actividad sin crear sistemas:** {proteccion['ejercicio']}

**Términos:** {terminos}
{caso_nvidia}
*Enfoque defensivo: reconocer, prevenir, documentar y escalar. No enseña a obtener información de forma indebida; la calificación jurídica de un hecho concreto corresponde a un abogado.*

"""

    bloque_reputacion = ""
    reputacion = spec.get("reputacion")
    if reputacion:
        micro, pyme, grande = reputacion["niveles"]
        terminos_r = " · ".join(f"{es} (*{en}*)" for es, en in reputacion["terminos"])
        caso_r = ""
        if reputacion.get("caso"):
            caso_r = (
                "\n**Simulación:** "
                f"[caso {reputacion['caso']['numero']} del expediente de reputación y crisis]"
                f"(../../../{CASOS_REPUTACION}#{reputacion['caso']['ancla']}). "
                f"{reputacion['caso']['lente']} Es una simulación ilustrativa, "
                "no una empresa real.\n"
            )
        plantilla_r = reputacion["plantilla"]
        bloque_reputacion = f"""## 🤝 Reputación y confianza: {reputacion['titulo']}

[Guía de reputación, crisis y confianza, sección {reputacion['seccion']}](../../../{GUIA_REPUTACION}#{reputacion['ancla']})

**Lente para esta clase:** {reputacion['lente']}

| Nivel | Medida proporcionada |
|---|---|
| **Emprendedor o microempresa** | {micro} |
| **Pyme** | {pyme} |
| **Gran empresa o multinacional** | {grande} |

**Obligación legal:** {reputacion['obligacion']}

**Recomendación profesional:** {reputacion['recomendacion']}

**Actividad:** {reputacion['ejercicio']}

**Plantilla:** [{plantilla_r['nombre']}](../../../{plantilla_r['ruta']})

**Términos:** {terminos_r}
{caso_r}
*Distingue lo que la ley exige de lo que conviene hacer. Las normas se leyeron en la Biblioteca del Congreso Nacional; verifica la versión vigente y consulta a un abogado antes de aplicarlas a un caso real.*

"""

    visual = spec.get("visual")
    if visual:
        seccion_visual = f"""## 🗺️ Modelo mental: {visual['titulo']}

> **La idea en una frase:** {visual['idea']}

![Esquema: {visual['titulo']}](modelo-mental.svg)

**{ETIQUETAS_LECTURA[clase['global_class'] % 3]}:** {visual['lectura']}

**{ETIQUETAS_ANALOGIA[clase['global_class'] % 4]}:** {visual['analogia']}

"""
        lineas_fundamento = "\n".join(
            f"- **{fuentes[a['fuente']]['title']}** ({fuentes[a['fuente']]['authority']}): {a['apoyo']}"
            for a in visual["fundamento"]
        )
        bloque_ejemplo_y_fundamento = f"""
### 4. {FORMATOS_EJEMPLO[visual.get('formato', 'caso')]}

{visual['ejemplo']}

### 5. En qué se apoya

{lineas_fundamento}

*Las lecturas de apoyo ofrecen marcos conceptuales; lo que exige la ley chilena se verifica en las fuentes oficiales de esta clase.*
"""
    else:
        seccion_visual = f"## 🗺️ Flujo de razonamiento\n\n{diagrama_clase(clase, spec)}\n\n"
        bloque_ejemplo_y_fundamento = ""

    if anterior:
        celda_anterior = (
            f"[← {anterior['global_class']:03d} · {anterior['title']}]"
            f"(../{ruta_clase(anterior).name}/README.md)"
        )
    else:
        celda_anterior = "**Inicio de la parte**"

    if siguiente:
        destino = (
            f"../{ruta_clase(siguiente).name}/README.md"
            if siguiente["part"] == clase["part"]
            else f"../../{ruta_parte(siguiente['part'], siguiente['part_title']).name}/{ruta_clase(siguiente).name}/README.md"
        )
        celda_siguiente = f"[{siguiente['global_class']:03d} · {siguiente['title']} →]({destino})"
    else:
        celda_siguiente = "**Fin del programa**"

    return f"""# Clase {numero:03d} — {clase['title']}

> **Parte {clase['part']:02d} · {pack['titulo']}** — clase {clase['class']} de {total_parte}

**Estado de evidencia:** `{pack['estado']}` · **Jurisdicción:** Chile-first · **Fecha base normativa:** {FECHA_BASE}<br>
**Decisión que habilita:** {spec['decision']}<br>
**Entregable:** {spec['entregable']}

## 🎯 Propósito

{spec['proposito']}

## 📚 Resultados de aprendizaje

Al finalizar esta clase podrás:

1. **Definir** con precisión los cuatro conceptos de la tabla siguiente y usarlos para describir un caso real.
2. **Explicar** por qué esta materia condiciona decisiones de otras partes del programa.
3. **Decidir** —{spec['decision']}— y justificar la decisión por escrito.
4. **Producir** el entregable de la clase y contrastarlo contra su criterio de aceptación.
5. **Distinguir** el dato estable del dato dinámico que exige revalidación en la fuente oficial.

## 🧩 Conceptos centrales

| Concepto | Comprensión verificable |
|---|---|
{conceptos}

{seccion_visual}## 📖 Desarrollo

### 1. El fondo del asunto

{spec['desarrollo']}

### 2. Cómo se traduce en la práctica

{spec['desarrollo2']}

### 3. Marco aplicable y quién interviene

{marco}

**Autoridades o contrapartes involucradas:** {autoridades}.
**Profesionales de apoyo:** {profesionales}. La participación concreta depende del riesgo, del
tamaño de la empresa y de la actividad económica.
{bloque_ejemplo_y_fundamento}
{bloque_caso}{bloque_actualizacion}{bloque_proteccion}{bloque_reputacion}{render_entorno(spec.get("entorno"))}{render_deuda_publica(spec.get("deuda_publica"))}{render_renovacion(spec.get("renovacion"))}## 🧪 Taller guiado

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

{spec['entregable'].capitalize()}.

Debe incluir decisión, supuestos, fuentes con fecha de consulta, responsable, riesgos
identificados y próximos pasos.

## 🏆 Reto verificable

Resuelve la misma materia para una segunda línea de negocio con distinta carga regulatoria y
explica por escrito **qué cambió, por qué y qué fuente lo determina**.

## ✅ Criterio de aceptación

{criterios}
- [ ] cada afirmación regulatoria está referida a una fuente oficial con fecha de consulta;
- [ ] los datos dinámicos quedan marcados para revalidación;
- [ ] hay un responsable asignado y evidencia reproducible del trabajo.

## ⚠️ Errores frecuentes

**Propios de esta clase:**

{errores_clase}

**Característicos de la parte {clase['part']:02d}:**

{errores_parte}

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

{preguntas}

## 🔗 Fuentes oficiales

{bloque_fuentes(ids_fuentes, fuentes, spec["decision"])}

Complementos del repositorio: [glosario](../../../docs/19_GLOSSARY.md) ·
[ruta de lecturas](../../../docs/15_BOOKS_AND_LEARNING_PATH.md) ·
[catálogo de fuentes](../../../docs/16_OFFICIAL_SOURCE_CATALOG.md).

> [!IMPORTANT]
> Material educativo. Para una decisión real de alto impacto hay que verificar la fuente oficial
> vigente y validar con el profesional competente.

---

| Anterior | Índice | Siguiente |
|---|---|---|
| {celda_anterior} | [Parte {clase['part']:02d}](../README.md) · [Programa](../../../README.md) | {celda_siguiente} |
"""


def render_parte(pack: dict, clases: list[dict], especificas: dict, fuentes: dict,
                 anterior: dict | None, siguiente: dict | None, etapa: dict) -> str:
    rango = f"{clases[0]['global_class']:03d}–{clases[-1]['global_class']:03d}"
    resultados = "\n".join(f"{i}. **{r[0].upper()}{r[1:]}**." for i, r in enumerate(pack["resultados"], 1))
    marco = "\n".join(f"- {item}" for item in pack["marco"])
    riesgos = "\n".join(f"- {r.capitalize()}." for r in pack["riesgos"])
    lecturas = "\n".join(f"- {item}" for item in pack["lecturas"])
    indice = "\n".join(
        f"| {c['class']:02d} | {c['global_class']:03d} | "
        f"[{c['title']}]({ruta_clase(c).name}/README.md) | "
        f"{especificas[c['global_class']]['decision']} |"
        for c in clases
    )

    # Glosario de la parte: los 56 conceptos de sus clases, sin repetir término.
    glosario: dict[str, str] = {}
    for c in clases:
        for termino, definicion in especificas[c["global_class"]]["conceptos"]:
            glosario.setdefault(termino, definicion)
    filas_glosario = "\n".join(
        f"| **{t}** | {d.capitalize()}. |" for t, d in sorted(glosario.items(), key=lambda x: x[0].lower())
    )

    nav_anterior = (
        f"[← Parte {anterior['part']:02d} · {anterior['titulo']}]"
        f"(../{ruta_parte(anterior['part'], anterior['titulo']).name}/README.md)"
        if anterior else "**Primera parte**"
    )
    nav_siguiente = (
        f"[Parte {siguiente['part']:02d} · {siguiente['titulo']} →]"
        f"(../{ruta_parte(siguiente['part'], siguiente['titulo']).name}/README.md)"
        if siguiente else "**Última parte**"
    )

    return f"""# Parte {pack['part']:02d} — {pack['titulo']}

> *{pack['lema']}*

{etapa['color']} **Etapa {etapa['etapa']} — {etapa['nombre']}** · salida de la etapa: {etapa['salida']}

**Estado de evidencia:** `{pack['estado']}` · **Clases:** {len(clases)} ({rango}) · **Fecha base normativa:** {FECHA_BASE}<br>
**Contenido central:** {pack['temario']}<br>
**Conceptos definidos en esta parte:** {len(glosario)}

## 🎯 De qué trata esta parte

{pack['narrativa']}

## 📚 Resultados de la parte

Al terminar esta parte podrás:

{resultados}

## 🗺️ Mapa de la parte

{pack['diagrama_render']}

## ⚖️ Marco aplicable

{marco}

**Autoridades o contrapartes:** {", ".join(pack['autoridades'])}.
**Profesionales de apoyo:** {", ".join(pack['profesionales'])}.

## ⚠️ Riesgos característicos

{riesgos}

## 📘 Las {len(clases)} clases

| # | Global | Clase | Decisión que habilita |
|---:|---:|---|---|
{indice}

## 🔤 Glosario de la parte

| Concepto | Definición operacional |
|---|---|
{filas_glosario}

## 🔗 Cómo se conecta

{pack['conexiones']}

## 📖 Pauta bibliográfica

{lecturas}

## 🏛️ Fuentes oficiales de la parte

{bloque_fuentes(pack['fuentes'], fuentes)}

---

| Anterior | Índice | Siguiente |
|---|---|---|
| {nav_anterior} | [Currículo](../../CURRICULUM.md) · [Programa](../../README.md) | {nav_siguiente} |
"""


def tabla_por_etapas(curriculo: list[dict], packs: dict, etapas: list[dict],
                     prefijo: str = "curriculum/") -> str:
    """Presenta las 24 partes agrupadas en etapas, con su promesa de salida.

    Una tabla plana de 24 filas no dice en qué momento del recorrido está cada
    parte; agrupadas por etapa se ve qué se obtiene al terminar cada tramo.
    """
    bloques = []
    for etapa in etapas:
        filas = []
        for parte in etapa["partes"]:
            pack = packs[parte]
            clases = [c for c in curriculo if c["part"] == parte]
            enlace = f"{prefijo}{ruta_parte(parte, pack['titulo']).name}/README.md"
            filas.append(
                f"| {parte:02d} | [{pack['titulo']}]({enlace}) | {len(clases)} "
                f"({clases[0]['global_class']:03d}–{clases[-1]['global_class']:03d}) "
                f"| {pack['temario']} | `{pack['estado']}` | [📘 leer]({enlace}) |"
            )
        total = sum(1 for c in curriculo if c["part"] in etapa["partes"])
        bloques.append(
            f"### {etapa['color']} Etapa {etapa['etapa']} — {etapa['nombre']}\n\n"
            f"{etapa['promesa']}\n\n"
            f"**Partes {etapa['partes'][0]:02d}–{etapa['partes'][-1]:02d} · {total} clases · "
            f"salida: {etapa['salida']}**\n\n"
            "| # | Parte | Clases | Contenido central | Evidencia | README |\n"
            "|---:|---|---:|---|---|---|\n" + "\n".join(filas)
        )
    return "\n\n".join(bloques)


MARCA_INICIO = "<!-- partes:inicio -->"
MARCA_FIN = "<!-- partes:fin -->"


def actualizar_readme(curriculo: list[dict], packs: dict, etapas: list[dict]) -> str:
    """Sustituye el bloque de partes del README por el generado desde el manifiesto.

    El README se escribe a mano salvo esta sección: dejarla manual garantizaba
    que la tabla de 24 partes se desincronizara al primer cambio de título.
    """
    readme = (RAIZ / "README.md").read_text(encoding="utf-8")
    if MARCA_INICIO not in readme or MARCA_FIN not in readme:
        raise SystemExit(
            f"ERROR: README.md sin los marcadores {MARCA_INICIO} / {MARCA_FIN}"
        )
    antes, resto = readme.split(MARCA_INICIO, 1)
    _, despues = resto.split(MARCA_FIN, 1)

    bloque = (
        f"\n## 🗂️ Las {len(packs)} partes, en {len(etapas)} etapas\n\n"
        "Cada parte tiene su **propio README** con narrativa, mapa visual, marco normativo, "
        "glosario propio y el índice de sus clases. Las etapas indican en qué momento del "
        "recorrido estás y qué obtienes al terminar cada tramo.\n\n"
        f"{tabla_por_etapas(curriculo, packs, etapas)}\n\n"
        f"➡️ **[Ver el currículo completo con el mapa del recorrido](CURRICULUM.md)** · "
        f"**[Glosario maestro](docs/19_GLOSSARY.md)**\n\n"
        "> [!NOTE]\n"
        "> Las partes 01–24 se estudian en orden: cada una da por sabido el vocabulario de las\n"
        "> anteriores. La única excepción es la parte 23, que aplica el marco completo a catorce\n"
        "> sectores y puede consultarse antes para elegir en cuál situarse.\n\n"
    )
    return antes + MARCA_INICIO + bloque + MARCA_FIN + despues


def render_curriculum(curriculo: list[dict], packs: dict, etapas: list[dict]) -> str:
    tabla = tabla_por_etapas(curriculo, packs, etapas)
    # El mapa se dibuja desde manifests/etapas.json: si cambia la agrupación de
    # partes, el diagrama la sigue en vez de quedar describiendo otro recorrido.
    grupos = []
    for etapa in etapas:
        cadena = " --> ".join(
            f'P{p}["{p:02d} · {packs[p]["corto"]}"]' for p in etapa["partes"]
        )
        cabecera = (
            f'    subgraph E{etapa["etapa"]}'
            f'["{etapa["color"]} Etapa {etapa["etapa"]} · {etapa["nombre"]}"]'
        )
        grupos.append(f"{cabecera}\n        {cadena}\n    end")
    cadena_etapas = " --> ".join(f"E{e['etapa']}" for e in etapas)
    cuerpo_mapa = "\n".join(grupos)
    mapa = f"```mermaid\nflowchart LR\n{cuerpo_mapa}\n    {cadena_etapas}\n```"

    return f"""# Currículo — {len(curriculo)} clases en {len(packs)} partes

Cada parte tiene su propio README con narrativa, mapa visual, marco normativo, glosario propio y
el índice de sus clases. Cada clase es una carpeta con un `README.md` autocontenido que incluye
diagrama de razonamiento, desarrollo, taller, criterio de aceptación y fuentes explicadas.

## 🗺️ Recorrido completo

{mapa}

## 📘 Las {len(packs)} partes, en {len(etapas)} etapas

{tabla}

## 🏷️ Estados de evidencia

| Estado | Significado |
|---|---|
| `VERIFICADO-FUENTE` | Referido a fuente oficial primaria o institucional |
| `GUIA-PRACTICA` | Síntesis educativa que debe adaptarse al caso concreto |
| `SECTORIAL` | Aplica solo si la actividad cae en ese sector |
| `DINAMICO` | Tasa, plazo, convocatoria o norma en transición que debe revisarse a la fecha de ejecución |

---

[← Inicio](README.md) · [Glosario maestro](docs/19_GLOSSARY.md) · [Estado verificable](STATUS.md)
"""


def render_glosario(curriculo: list[dict], packs: dict, especificas: dict) -> str:
    """Glosario maestro construido desde los conceptos de las 336 clases."""
    entradas: dict[str, dict] = {}
    for clase in curriculo:
        spec = especificas[clase["global_class"]]
        # Los términos del bloque macrofinanciero entran al glosario maestro sin
        # alterar los cuatro conceptos centrales de la clase.
        terminos = list(spec["conceptos"]) + (spec.get("entorno") or {}).get("terminos", [])
        for termino, definicion in terminos:
            registro = entradas.setdefault(
                termino, {"definicion": definicion, "clases": [], "partes": set()}
            )
            registro["clases"].append(clase)
            registro["partes"].add(clase["part"])

    por_letra: dict[str, list] = {}
    for termino in sorted(entradas, key=lambda t: (unicodedata.normalize("NFKD", t.lower()), t)):
        inicial = unicodedata.normalize("NFKD", termino[0].upper())[0]
        por_letra.setdefault(inicial, []).append(termino)

    indice = " · ".join(f"[{letra}](#{letra.lower()})" for letra in sorted(por_letra))

    secciones = []
    for letra in sorted(por_letra):
        filas = []
        for termino in por_letra[letra]:
            registro = entradas[termino]
            primera = registro["clases"][0]
            ruta = (
                f"../curriculum/{ruta_parte(primera['part'], primera['part_title']).name}/"
                f"{ruta_clase(primera).name}/README.md"
            )
            referencia = f"[{primera['global_class']:03d}]({ruta})"
            otras = len(registro["clases"]) - 1
            if otras:
                referencia += f" +{otras}"
            filas.append(
                f"| **{termino}** | {registro['definicion'].capitalize()}. | {referencia} |"
            )
        secciones.append(
            f"### {letra}\n\n| Concepto | Definición operacional | Clase |\n|---|---|---|\n"
            + "\n".join(filas)
        )

    cuerpo = "\n\n".join(secciones)
    partes_glosario = "\n".join(
        f"| {p:02d} | [{packs[p]['titulo']}]"
        f"(../curriculum/{ruta_parte(p, packs[p]['titulo']).name}/README.md#-glosario-de-la-parte) |"
        for p in sorted(packs)
    )

    return f"""# Glosario maestro

{len(entradas)} conceptos con definición operacional, extraídos de las {len(curriculo)} clases del
programa. Este archivo **se genera**: cada término proviene de la tabla «Conceptos centrales» de
la clase donde se introduce, de modo que la definición del glosario y la de la clase nunca
divergen.

La columna **Clase** enlaza a la clase donde el concepto se introduce; `+n` indica en cuántas
clases adicionales vuelve a aparecer.

**Índice alfabético:** {indice}

## Términos

{cuerpo}

## Glosarios por parte

Cada parte reúne además los conceptos de sus propias clases:

| # | Parte |
|---:|---|
{partes_glosario}

---

[← Inicio](../README.md) · [Currículo](../CURRICULUM.md) · [Catálogo de fuentes](16_OFFICIAL_SOURCE_CATALOG.md)
"""


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true",
                        help="no escribe; falla si hay archivos desactualizados")
    args = parser.parse_args()

    curriculo, packs, fuentes, especificas, etapas = cargar_datos()
    etapa_de = {p: e for e in etapas for p in e["partes"]}
    for parte, pack in packs.items():
        pack["_total_clases"] = sum(1 for c in curriculo if c["part"] == parte)
        pack["diagrama_render"] = "```mermaid\n" + pack["diagrama"] + "\n```"

    pendientes: list[tuple[Path, str]] = []

    for indice, clase in enumerate(curriculo):
        anterior = curriculo[indice - 1] if indice else None
        siguiente = curriculo[indice + 1] if indice + 1 < len(curriculo) else None
        # El enlace "anterior" solo se dibuja dentro de la misma parte: cruzarlo
        # produciría una ruta relativa que rompe al cambiar de carpeta padre.
        if anterior and anterior["part"] != clase["part"]:
            anterior = None
        contenido = render_clase(
            clase, packs[clase["part"]], especificas[clase["global_class"]],
            fuentes, anterior, siguiente,
        )
        pendientes.append((ruta_clase(clase) / "README.md", contenido))
        visual = especificas[clase["global_class"]].get("visual")
        if visual:
            pendientes.append((
                ruta_clase(clase) / "modelo-mental.svg",
                dibujar(clase["global_class"], packs[clase["part"]]["titulo"],
                        etapa_de[clase["part"]]["etapa"], {**visual, "alt": f"{visual['titulo']}. {visual['lectura']}"}),
            ))

    for parte, pack in packs.items():
        clases = [c for c in curriculo if c["part"] == parte]
        pendientes.append((
            ruta_parte(parte, pack["titulo"]) / "README.md",
            render_parte(pack, clases, especificas, fuentes,
                         packs.get(parte - 1), packs.get(parte + 1), etapa_de[parte]),
        ))

    pendientes.append((RAIZ / "CURRICULUM.md", render_curriculum(curriculo, packs, etapas)))
    pendientes.append((RAIZ / "README.md",
                       actualizar_readme(curriculo, packs, etapas)))
    pendientes.append((RAIZ / "docs" / "19_GLOSSARY.md",
                       render_glosario(curriculo, packs, especificas)))

    # Carpetas de clase que ya no corresponden a ninguna entrada del manifiesto:
    # aparecen al renombrar una clase y dejarían READMEs huérfanos en el sitio.
    esperadas = {ruta_clase(c) for c in curriculo}
    huerfanas = sorted(
        p for p in CURRICULUM.glob("part-*/class-*") if p.is_dir() and p not in esperadas
    )

    desactualizados = []
    for ruta, contenido in pendientes:
        actual = ruta.read_text(encoding="utf-8") if ruta.exists() else None
        if actual == contenido:
            continue
        desactualizados.append(ruta.relative_to(RAIZ).as_posix())
        if not args.check:
            ruta.parent.mkdir(parents=True, exist_ok=True)
            ruta.write_text(contenido, encoding="utf-8")

    if args.check:
        problemas = desactualizados + [f"huérfana: {p.relative_to(RAIZ).as_posix()}" for p in huerfanas]
        if problemas:
            print("ERROR: el currículo no está sincronizado con los manifiestos:")
            for ruta in problemas[:20]:
                print(f"  - {ruta}")
            if len(problemas) > 20:
                print(f"  ... y {len(problemas) - 20} más")
            print("Ejecuta: python scripts/generar_clases.py")
            return 1
        print(f"OK: {len(pendientes)} archivos sincronizados con los manifiestos")
        return 0

    for carpeta in huerfanas:
        for archivo in sorted(carpeta.rglob("*"), reverse=True):
            archivo.unlink() if archivo.is_file() else archivo.rmdir()
        carpeta.rmdir()
        print(f"  eliminada carpeta huérfana: {carpeta.relative_to(RAIZ).as_posix()}")

    print(f"OK: {len(pendientes)} archivos generados ({len(desactualizados)} actualizados)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
