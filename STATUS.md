# Estado del programa

Números verificables contra el repositorio. Cada cifra se puede reproducir con los comandos de la
sección final; el CI vuelve a comprobarlas en cada push.

## Contenido

| Métrica | Valor |
|---|---:|
| Versión | 1.2.0 |
| Etapas | 6 |
| Partes | 24 |
| Clases | 336 |
| Clases por parte | 14 |
| Palabras totales del currículo | 587.465 |
| Palabras por clase | 1.343–3.342 (mediana 1.668) |
| Diagramas mermaid | 360 (uno por clase + uno por parte) |
| Conceptos con definición operacional | 1.344 |
| Términos del glosario maestro | 1.284 |
| Preguntas de comprobación | 1.008 (3 por clase) |
| Decisiones habilitadas (una por clase) | 336 |
| Entregables definidos | 336 |
| Criterios de aceptación específicos | 336 conjuntos |
| Narrativas de parte | 24 |
| Manuales transversales (`docs/`) | 26 |
| Casos empresariales y sectoriales (`case-studies/`) | 26 (20 líneas de negocio + MEDVi y NVIDIA transversales + dos expedientes: reputación y crisis, riesgo macrofinanciero, deuda pública y renovación de créditos) |
| Plantillas operativas (`templates/`) | 41 |
| Fuentes en el registro | 135 (134 citadas · 131 verificadas · 4 pendientes) |
| Cuerpos normativos mapeados | 60 |
| Revalidación de fuentes | por fuente (`accessed` en `sources/bibliography.json`); última pasada 2026-11-05 |

## Publicación

| Superficie | Valor |
|---|---:|
| Páginas del sitio HTML | 469 |
| Enlaces internos verificados en el sitio | todos los enlaces relativos generados |
| Manual integral en PDF | 1.756 páginas · ~4,8 MB |
| PDF por parte | 24 |
| Workflows de CI | 4 |
| Dependencias de terceros | 2, fijadas a versión exacta |

## Cobertura por estado de evidencia

| Estado | Partes |
|---|---:|
| `VERIFICADO-FUENTE` | 9 |
| `GUIA-PRACTICA` | 10 |
| `DINAMICO` | 3 |
| `SECTORIAL` | 2 |

## Controles automáticos

| Control | Qué verifica |
|---|---|
| `scripts/generar_clases.py --check` | que ningún README de clase o parte, ni `CURRICULUM.md`, ni el glosario, ni el bloque de partes del README estén desincronizados respecto de su manifiesto, y que no queden carpetas huérfanas |
| `scripts/validar_estructura.py` | coherencia de manifiestos, existencia de las 336 clases, las 13 secciones obligatorias por clase y las 9 de cada parte, presencia del diagrama, todos los enlaces relativos y que las fuentes sean https |
| `scripts/validar_encoding.py` | UTF-8 sin BOM y sin mojibake, por round-trip cp1252 en vez de lista de secuencias |
| `scripts/generar_sitio.py` | que las 469 páginas de contenido compilen y que ninguno de sus enlaces internos rompa |
| `scripts/generar_manual.py` | que el manual compile y que la portada y el número de páginas sean los esperados |
| `markdownlint-cli2` | Markdown estructuralmente válido en todo el repositorio |
| `python -m unittest discover -s tests` | 106 pruebas de currículo, anexos, manifiestos, pedagogía, fuentes, etapas, sincronía, expediente de viabilidad, integración MEDVi, integración de inteligencia económica y protección del conocimiento e integración de reputación, crisis y confianza (incluida la vigencia de la Ley 21.719) y las cifras de los casos de riesgo macrofinanciero de deuda pública y de renovación de créditos |
| `gitleaks` | ausencia de secretos en el árbol de archivos |
| `bandit` | análisis estático de los scripts de Python |
| `pip-audit` | vulnerabilidades conocidas en las dependencias fijadas |

## Cómo reproducir las cifras

```bash
# Partes y clases
ls -d curriculum/part-* | wc -l
find curriculum -mindepth 3 -name README.md | wc -l

# Palabras del currículo
find curriculum -mindepth 3 -name README.md -exec cat {} + | wc -w

# Diagramas
grep -rl '```mermaid' curriculum | wc -l

# Términos del glosario y fuentes
grep -c '^| \*\*' docs/19_GLOSSARY.md
python -c "import json;print(len(json.load(open('sources/bibliography.json',encoding='utf-8'))['entries']))"
python scripts/verify-sources

# Páginas del sitio y del manual
python scripts/generar_sitio.py && find site -name '*.html' | wc -l
python scripts/generar_manual.py
```

## Lo que estos controles no garantizan

El CI verifica estructura, sincronía, codificación, enlaces y que los artefactos compilen.
**No verifica exactitud jurídica ni vigencia normativa**: eso exige revisión humana contra la
fuente oficial. Las partes marcadas como `DINAMICO` cambian por definición, y el resto envejece
con cada reforma.

Última revisión manual de la base normativa: **2026-08-07**; la Ley 21.850 se incorporó el
**2026-11-05** (texto del Diario Oficial) con circulares del SII pendientes. La base legal de la guía de
inteligencia económica y protección del conocimiento (Ley 19.039, Código Penal arts. 284 a 284 sexies,
Leyes 21.595, 21.459 y 20.169, Código del Trabajo) se verificó el **2026-11-12**; el caso NVIDIA está
abierto a esa fecha. La base legal de la guía de reputación, crisis y confianza (Leyes 19.496, 19.733, 20.730, 21.131, 21.643, 21.663, 21.719, 21.855, 16.744, 20.720 y 18.045; Código del Trabajo y Código Penal arts. 412 a 431) se leyó en el texto consolidado de la BCN el **2026-11-25**; allí se detectó que la Ley 21.855 fijó la vigencia de la Ley 21.719 en el **2027-10-15**.
