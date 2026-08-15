<div align="center">

# ShouldIApply

**¿Merece la pena que eche este currículum?**

Herramienta local que compara **tu propio perfil** con una oferta de empleo
y te dice, requisito por requisito, dónde encajas y dónde no.

[![Licencia: AGPL v3](https://img.shields.io/badge/Licencia-AGPL_v3-blue.svg)](LICENSE)
[![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-blue.svg)](https://www.python.org/)
[![Estado: F0](https://img.shields.io/badge/Estado-F0_cimientos-orange.svg)](docs/BITACORA.md)
[![Sin telemetría](https://img.shields.io/badge/Telemetr%C3%ADa-ninguna-brightgreen.svg)](#privacidad)

[English](README.en.md) · [Bitácora del proyecto](docs/BITACORA.md)

</div>

---

> [!IMPORTANT]
> **Finalidad declarada.** Esta herramienta está destinada a que **una persona
> evalúe su propio perfil** frente a una oferta de empleo. **No** está destinada
> a que una empresa, una agencia de colocación ni ningún tercero evalúe,
> filtre o clasifique candidatos.
>
> Ver [Marco normativo](#marco-normativo).

> [!WARNING]
> **Proyecto en construcción.** Ahora mismo existen los modelos de datos, una
> primera regla del motor y sus tests. **Todavía no hay nada instalable ni
> utilizable.** Este README describe el diseño, no un producto terminado.

---

## El problema

Lees una oferta con dieciocho requisitos. Algunos los cumples, otros no, y de
unos cuantos no estás seguro. Decides en treinta segundos y por instinto si
mandar el currículum o no.

Y hay una pregunta que casi nunca te haces: de los requisitos que crees no
cumplir, **¿cuántos no cumples de verdad y cuántos simplemente no has escrito
en el currículum?**

Esa segunda categoría se arregla esta tarde. La primera no.

## Qué hace

Compara una oferta con tu perfil y devuelve un veredicto por cada requisito,
citando la línea concreta que lo sustenta en ambos lados.

| Veredicto | Significa |
|---|---|
| `CUMPLE` | Tu perfil lo satisface. |
| `PARCIAL` | Lo satisface a medias. |
| `NO CUMPLE` | Tu perfil dice algo que no lo satisface. |
| `NO CONSTA` | **Tu perfil no dice nada al respecto.** |

`NO CONSTA` es la categoría que justifica el proyecto. No es lo mismo *no
tener* el carnet de conducir que *no haber puesto* si lo tienes.

**No hay puntuación porcentual.** Un «85 % de compatibilidad» finge una
precisión que no existe. El resumen es del tipo `3 de 5 excluyentes`.

## Cómo funciona

Tres capas, y la del medio es la que decide:

```
   ┌──────────────┐      ┌─────────────────┐      ┌──────────────┐
   │ 1. EXTRACCIÓN│      │ 2. MOTOR        │      │ 3. REDACCIÓN │
   │              │ ───► │    DE REGLAS    │ ───► │              │
   │  Un LLM lee  │      │                 │      │  Un LLM      │
   │  y estructura│      │  Determinista.  │      │  explica el  │
   │              │      │  Decide él.     │      │  veredicto   │
   └──────────────┘      └─────────────────┘      └──────────────┘
                          ▲
                          └── Aquí no hay IA.
                              Mismos datos, mismo resultado, siempre.
```

**El modelo de lenguaje no decide nunca.** Extrae y redacta. El veredicto sale
de un motor determinista, reproducible y cubierto por tests. Cambiar de modelo
de IA no altera el resultado.

## Privacidad

- **Todo ocurre en tu equipo.** Sin cuentas, sin servidor, sin envío automático.
- **Sin telemetría de ninguna clase.**
- **Modo copiar-y-pegar por defecto:** el programa genera un texto que tú pegas
  en el chat de IA que prefieras, y pegas la respuesta de vuelta. Ves
  exactamente qué se envía, porque lo envías tú.
- Tu currículum y tu historial de candidaturas se guardan fuera del directorio
  de instalación, y nunca en el repositorio.

## Decisiones de diseño

La parte más interesante de este proyecto no es lo que hace, sino lo que
deliberadamente **no** hace.

<details>
<summary><b>Por qué no se entrena ni se afina el modelo</b></summary>

<br>

Afinar un modelo (*fine-tuning*) enseña formato y estilo, no criterio. Para que
mejorara el juicio harían falta cientos de pares oferta/perfil etiquetados a
mano, y crearlos sería el 90 % del proyecto. Con pocos ejemplos, el modelo se
sobreajusta y empeora.

**En su lugar:** una base de conocimiento declarativa en YAML —reglas,
equivalencias, catálogos— versionada en git. Al no ser pesos de un modelo, se
puede leer, comparar entre versiones, revisar y compartir. Lo que parecía una
limitación resulta ser la ventaja.

Y un conjunto de referencia (*golden set*) de pares etiquetados a mano que se
ejecuta cada vez que se toca una regla, para saber si un cambio mejora o
empeora en lugar de suponerlo.

</details>

<details>
<summary><b>Por qué el veredicto no lo da la IA</b></summary>

<br>

Un modelo de lenguaje cuenta mal los años de experiencia, no es reproducible
entre ejecuciones y no permite justificar por qué dijo lo que dijo.

El veredicto tiene que poder auditarse y probarse. Por eso lo emite un motor
determinista, y la IA solo se encarga de lo que las reglas no pueden hacer:
reconocer que «gestión de redes sociales» y «community management» son lo
mismo.

**Efecto colateral:** una regla maliciosa como mucho produce un veredicto
erróneo. No ejecuta nada.

</details>

<details>
<summary><b>Por qué copiar-y-pegar en lugar de una API</b></summary>

<br>

Una API en la nube significaría currículums saliendo hacia un tercero. Un
modelo local exige hardware que mucha gente no tiene.

El modo copiar-y-pegar elimina las dos barreras: funciona en cualquier equipo,
no necesita clave de API, y el usuario ve literalmente el texto que envía.

Además tiene una consecuencia elegante: en ese modo el programa **no es un
sistema de IA**, sino un generador de indicaciones y un analizador de
respuestas. La IA la pone el usuario, en su cuenta y bajo su responsabilidad.

</details>

<details>
<summary><b>Por qué no hay un porcentaje de compatibilidad</b></summary>

<br>

Porque sería mentira. Un número único agrega cosas que no son agregables —un
requisito excluyente y uno valorable no pesan igual— y transmite una precisión
que los datos no soportan.

`3 de 5 excluyentes` dice exactamente lo que se sabe. `62 % compatible` dice
más de lo que se sabe.

</details>

<details>
<summary><b>Excluyente frente a valorable</b></summary>

<br>

Los anuncios en español mezclan «imprescindible», «requisitos mínimos», «se
valorará» y «deseable». A veces cuelan un requisito excluyente real dentro de
la sección de valorables.

Sin esa distinción, cualquier resultado es ruido. Por eso no es un campo
opcional añadido después: está en el modelo de datos desde la primera línea de
código.

</details>

El razonamiento completo —incluido lo que se probó y falló— está en la
[bitácora del proyecto](docs/BITACORA.md).

## Estado

| Fase | Contenido | Estado |
|---|---|---|
| **F0** | Modelos de datos y motor de reglas con tests | En curso |
| **F1** | Beta mínima: perfil en YAML, pegar anuncio, informe en texto | Pendiente |
| **F2** | Importación de PDF y OCR de imagen | Pendiente |
| **F3** | Sugerencias de mejora ancladas a catálogo cerrado | Pendiente |
| **F4** | Adaptadores de API (local, compatibles OpenAI, nativos) | Pendiente |

## Desarrollo

```bash
git clone https://github.com/<usuario>/ShouldIApply.git
cd ShouldIApply

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -e ".[dev]"

pytest -q                        # tests
ruff check src tests             # estilo y convenciones
mypy src tests                   # tipado estricto
```

Requiere Python 3.11 o superior.

## Marco normativo

> [!NOTE]
> Esto no es asesoramiento legal. Es el razonamiento del autor, sujeto a error
> y a cambios en la normativa.

El [Reglamento (UE) 2024/1689](https://eur-lex.europa.eu/eli/reg/2024/1689/oj)
clasifica como de alto riesgo los sistemas de IA destinados a la selección y
evaluación de candidatos (Anexo III, punto 4, letra a).

Esa clasificación depende de la **finalidad prevista**. Una herramienta que una
persona ejecuta sobre su propio perfil, en su propio equipo, sin transmitir el
resultado a nadie, no está destinada a esa finalidad.

- **Art. 2.10** — el Reglamento no alcanza el uso personal de carácter no profesional.
- **Art. 2.12** — exclusión para sistemas publicados bajo licencia libre y de código abierto.
- **Anexo III, 4(a)** — reclutamiento y evaluación de candidatos. Fuera del alcance declarado.

**La línea que no se cruza:** si el resultado sale del equipo del usuario, o si
una organización lo usa para decidir sobre otras personas, cambia la
clasificación por completo.

## Licencia

[GNU Affero General Public License v3.0](LICENSE).

Software libre. Puedes usarlo, estudiarlo, modificarlo y distribuirlo. Si lo
ofreces como servicio en red, debes publicar tus cambios.

Las secciones 15 y 16 de la licencia incluyen la exención de garantía y la
limitación de responsabilidad: **el programa se distribuye sin garantía de
ninguna clase**. El resultado es orientativo y puede no coincidir con la
valoración real de un empleador. El uso inadecuado es responsabilidad del
usuario final.

---

<div align="center">
<sub>Proyecto personal · <a href="docs/BITACORA.md">Bitácora completa</a></sub>
</div>
