# Bitácora del proyecto ShouldIApply

**Proyecto:** ShouldIApply — Evaluador de compatibilidad entre perfil laboral y oferta de empleo
**Autor:** Carlos
**Inicio:** 2026-08-08
**Estado global:** F0 con esqueleto funcionando y verificado en local (2026-08-10): 8 tests en verde, `ruff` y `mypy --strict` limpios. Siguiente: T-006, reglas en YAML.
**Versión de la bitácora:** 1.9

---

## Reglas de trabajo

> Acordadas el 2026-08-08. Aplican a toda sesión de trabajo sobre este proyecto.

| # | Regla |
|---|-------|
| 1 | Consultar siempre la bitácora antes de trabajar. |
| 2 | Mantenerla al día, aunque sea con una anotación mínima. |
| 3 | Nunca hacer suposiciones: contrastar siempre lo que se afirma. Si no hay datos ni fuentes disponibles, **notificar claramente que se trata de una suposición**. |
| 4 | Nunca dar nada por supuesto: preguntar para aclarar ante cualquier ambigüedad, en lugar de interpretar por cuenta propia. |
| 5 | Las investigaciones llevan nombres cortos y descriptivos. |
| 6 | Las investigaciones se almacenan en la memoria del proyecto, en markdown. |
| 7 | La bitácora prevalece sobre la conversación. Si el chat la contradice, gana la bitácora y se resuelve la discrepancia antes de seguir. |
| 8 | Cambiar una decisión exige anular la anterior por escrito: se marca `[ANULADA]`, se apunta el motivo y la nueva referencia a la antigua. |
| 9 | Toda idea nueva entra como propuesta en la bitácora, no en el código. |
| 10 | Lo que falló también se anota. |
| 11 | **A)** Nombres de código, archivos y carpetas en inglés. **B)** Toda función, clase y elemento propio lleva docstring en inglés, estilo Google. **C)** Se siguen los estándares PEP 8, con anotaciones de tipo obligatorias y `mypy` estricto. |

---

## Cómo usar esta bitácora

**Identificadores.** Cada entrada lleva un ID para poder referenciarla desde otras secciones:

| Prefijo | Sección |
|---------|---------|
| `T-###` | Tarea |
| `P-###` | Problema |
| `D-###` | Decisión |
| `X-###` | Descartado |
| `N-###` | Anotación |
| `DT-###` | Deuda técnica |
| `I-###` | Investigación |

Los números no se reutilizan nunca, aunque la entrada se anule. Una entrada anulada se marca `[ANULADA]` y se deja escrita, con la referencia a la que la sustituye.

**Estados de tarea:** `PENDIENTE` · `EN CURSO` · `TERMINADA` · `BLOQUEADA` · `ABANDONADA`

**Cuándo se escribe.** Al terminar cada sesión de trabajo, aunque sea una línea. Una bitácora que se rellena "cuando haya algo importante" se queda vacía.

**Regla de oro.** Si una decisión te costó más de diez minutos de pensar, se anota. El "yo" de dentro de tres meses no va a recordar por qué.

---

## 0. Fases del proyecto

> Cada fase se entrega funcionando antes de abrir la siguiente. Las fases 5+ son condicionales: solo se abren si aparece la necesidad real, no por si acaso.

| Fase | Objetivo | Estado |
|------|----------|--------|
| **F0 — Cimientos** | Modelos de datos Pydantic + motor de reglas aislado, con tests. Sin LLM, sin interfaz. | PENDIENTE |
| **F1 — Beta mínima** | Perfil en YAML a mano + pegar texto del anuncio + modo copiar-y-pegar + informe en texto. | PENDIENTE |
| **F2 — Entrada cómoda** | Importación de PDF. Después, OCR de imagen. | PENDIENTE |
| **F3 — Sugerencias de mejora** | Punto 5 del planteamiento original, anclado a catálogo cerrado. | PENDIENTE |
| **F4 — Multi-motor** | Adaptadores de API (local, compatibles OpenAI, nativos). | PENDIENTE |
| **F5 — Modo inverso** *(condicional)* | Evaluar N anuncios guardados contra el perfil y ordenarlos. | NO ABIERTA |
| **F6 — Reglas compartibles** *(condicional)* | Solo si alguien las pide. | NO ABIERTA |
| **F7 — Telemetría de concordancia** *(condicional)* | Solo si hay usuarios reales. | NO ABIERTA |
| **F8 — Formulario subjetivo** *(condicional)* | Punto 6 del planteamiento original. Como capa de contraste, no como puntuación. | NO ABIERTA |

---

## 1. Tareas

| ID | Tarea | Fase | Estado | Notas |
|----|-------|------|--------|-------|
| T-001 | Decidir nombre del proyecto | F0 | **TERMINADA** | `ShouldIApply`. Ver D-016 e I-001 |
| T-002 | Crear repositorio + `.gitignore` **antes** del primer commit | F0 | **EN CURSO** | Repo creado y clonado. Falta commit de `.gitignore` y `.gitattributes`. Ver N-001 |
| T-018 | Rellenar la descripción del repositorio con la finalidad declarada | F0 | PENDIENTE | Se lee antes que el README. Ver D-011 |
| T-019 | Configurar `git` con el correo `noreply` de GitHub | F0 | **TERMINADA** | Verificado 2026-08-09 en `git log`. Sin correo real en el historial |
| T-022 | Decidir si `BITACORA.md` se versiona en el repositorio | F0 | **TERMINADA** | Sí, en `docs/BITACORA.md`. Ver D-022 |
| T-023 | Enlazar la bitácora desde el README | F1 | **TERMINADA** | Enlazada en la cabecera y en decisiones de diseño |
| T-024 | Sustituir `<usuario>` por la ruta real del repositorio en ambos README | F1 | PENDIENTE | Marcador de posición dejado a propósito |
| T-020 | Andamiaje del proyecto: `pyproject.toml`, entorno virtual, estructura `src/`, configuración de ruff/mypy/pytest | F0 | **TERMINADA** | Verificado 2026-08-09: `pip install -e ".[dev]"` sin errores. Ver D-021 |
| T-021 | Decidir dónde se respaldan las investigaciones | F0 | **TERMINADA** | Resuelto por D-022: van en git, dentro de `docs/research/` |
| T-003 | Definir modelo `JobPosting` (Pydantic) | F0 | **TERMINADA** | `job_posting.py`. Nombre corregido a inglés por Regla 11A |
| T-004 | Definir modelo `CandidateProfile` (Pydantic) | F0 | **TERMINADA** | `candidate_profile.py` |
| T-005 | Definir modelo `Assessment` (Pydantic) | F0 | **TERMINADA** | `assessment.py`. Cuatro estados, ver D-006 |
| T-006 | Esquema YAML de reglas + carga con `safe_load` | F0 | PENDIENTE | Ver D-013 |
| T-007 | Motor de reglas: `(JobPosting, CandidateProfile) → Assessment` | F0 | **EN CURSO** | Primera regla verificada en el equipo del autor el 2026-08-10. Faltan las demás reglas |
| T-008 | Tests del motor con fixtures sintéticos | F0 | **EN CURSO** | 8 tests en verde en el equipo del autor. Crecen con cada regla nueva |
| T-009 | Prompt de extracción de oferta + esquema de salida | F1 | PENDIENTE | |
| T-010 | Parseador tolerante de respuesta pegada | F1 | PENDIENTE | Ver N-006 |
| T-011 | Generador de informe en texto | F1 | PENDIENTE | |
| T-012 | Rutas de datos con `platformdirs` | F1 | PENDIENTE | Ver D-007 |
| T-013 | Migraciones SQLite con `PRAGMA user_version` | F1 | PENDIENTE | Ver D-008 |
| T-014 | Golden set inicial (20-30 pares etiquetados a mano) | F1 | PENDIENTE | Ver D-009 |
| T-015 | README: finalidad declarada + marco normativo + exención | F1 | **TERMINADA** | `README.md` y `README.en.md` redactados el 2026-08-10. Ver D-011, D-024 |
| T-016 | `LICENSE` con AGPL-3.0 | F1 | PENDIENTE | Ver D-005 |
| T-017 | Comprobar el nombre en EUIPO cuando el servicio esté operativo | F0 | PENDIENTE | Única verificación de marca que falta. Ver I-001 |

---

## 2. Problemas y soluciones

> Formato: **Problema** → **Causa** → **Solución aplicada** → **Por qué esa y no otra** → **Resultado**.
> Se anotan también los problemas que **no** se resolvieron: saber qué se intentó y falló vale tanto como saber qué funcionó.

### P-001 — `ModuleNotFoundError` al ejecutar los tests por primera vez
- **Fecha:** 2026-08-10
- **Problema:** `pytest` fallaba con `No module named 'shouldiapply.engine.rules_engine'`.
- **Causa:** el archivo se había guardado en una carpeta distinta a `src/shouldiapply/engine/`.
- **Solución aplicada:** mover el archivo a su sitio.
- **Cómo se localizó:** leyendo la traza de abajo arriba. El error se producía *dentro* de `engine/__init__.py`, no al importar `shouldiapply`, así que el paquete estaba bien montado y lo que faltaba era el módulo concreto. Si el problema hubiera sido de rutas o de instalación, habría fallado en la primera línea.
- **Resultado:** 8 tests en verde.
- **Relacionado con:** T-008

### P-002 — `ruff` marcaba archivos sin línea final
- **Fecha:** 2026-08-10
- **Problema:** varios avisos al ejecutar `ruff check`.
- **Causa:** archivos sin salto de línea al final (regla `W292`).
- **Solución aplicada:** añadir la línea final.
- **Por qué la regla existe:** POSIX define una línea de texto como una secuencia terminada en salto de línea. Sin él, herramientas como `cat`, `diff` o `git` muestran la última línea pegada a lo siguiente, y `git` marca `\ No newline at end of file` en cada diff.
- **Resultado:** `ruff` limpio.
- **Relacionado con:** D-021

<!--
### P-00X — Título breve
- **Fecha:** AAAA-MM-DD
- **Problema:**
- **Causa:**
- **Solución aplicada:**
- **Por qué esa:**
- **Resultado:**
- **Relacionado con:** T-###, D-###
-->

---

## 3. Decisiones tomadas

### D-001 — Arquitectura en tres capas
- **Fecha:** 2026-08-08
- **Decisión:** El LLM extrae y normaliza → un motor determinista compara y decide → el LLM redacta la explicación a partir del veredicto ya calculado.
- **Motivo:** Un LLM no cuenta bien los años de experiencia, no es reproducible entre ejecuciones y no permite justificar por qué dijo lo que dijo. El veredicto tiene que ser auditable y testeable.
- **Implementación:** Cuatro módulos que se comunican solo por los modelos Pydantic: `extractor/`, `perfil/`, `motor/`, `informe/`. El motor no sabe nada de LLMs, PDFs ni OCR.
- **Consecuencia útil:** Cambiar de motor de IA no altera el veredicto. La variación entre modelos afecta a la extracción y la redacción, no a la decisión.

### D-002 — El LLM no decide, nunca
- **Fecha:** 2026-08-08
- **Decisión:** El veredicto sale exclusivamente del motor de reglas.
- **Motivo:** Reproducibilidad, trazabilidad y superficie de ataque. Una regla envenenada como mucho produce un veredicto erróneo; no ejecuta nada.
- **Implementación:** El motor solo recibe estructuras validadas. Nada sin validar entra.

### D-003 — Dos contenedores separados según naturaleza del dato
- **Fecha:** 2026-08-08
- **Decisión:** Base de conocimiento (reglas, equivalencias, rúbricas, catálogo de red flags) en **YAML versionado en git**. Datos personales (CV, perfil, anuncios, evaluaciones) en **SQLite fuera del repositorio**.
- **Motivo:** El conocimiento es pequeño, jerárquico, de lectura mayoritaria y necesita ser diffable y publicable. Los datos personales son muchos registros con consultas e historial. SQLite es binario: no se puede revisar qué cambió.
- **Implementación:** Configuración en capas — `reglas/base/` (viene con la app, se reemplaza al actualizar) y `reglas/usuario/` (nunca se toca). Se fusionan al cargar; la capa de usuario gana.
- **Aclaración (2026-08-08, posterior):** los nombres de carpeta pasan a inglés por la Regla 11A: **`rules/base/`** y **`rules/user/`**. No es anulación: la decisión de fondo no cambia, solo la grafía.

### D-004 — Modo copiar-y-pegar como modo **por defecto**
- **Fecha:** 2026-08-08
- **Decisión:** El programa genera un prompt que el usuario pega en el chat que quiera, y pega la respuesta de vuelta. La API es la opción avanzada.
- **Motivo:** Elimina la barrera de hardware y la de conseguir una API key, y el usuario ve exactamente qué se envía —importante cuando lo que viaja es su CV. Menos dependencias y menos cosas que fallan.
- **Consecuencia normativa:** En ese modo el programa **no es un sistema de IA**: es un generador de prompts y un parseador. La IA la pone el usuario, en su cuenta y bajo su responsabilidad.

### D-005 — Licencia AGPL-3.0
- **Fecha:** 2026-08-08
- **Decisión:** AGPL-3.0 para el código.
- **Motivo:** (a) Es licencia libre y de código abierto, lo que mantiene la exención del art. 2.12 RIA. (b) La cláusula de red impide que alguien lo monte como servicio de pago sin liberar los cambios. (c) Sus secciones 15 y 16 ya incluyen exención de garantía y limitación de responsabilidad.
- **Sustituye a:** la idea inicial de licencia no comercial. Ver X-006.
- **Efecto colateral positivo:** PyMuPDF (AGPL) deja de ser problemático por incompatibilidad de licencia. Ver N-004.

### D-006 — Cuatro estados de veredicto, sin porcentaje único
- **Fecha:** 2026-08-08
- **Decisión:** Por cada requisito: `CUMPLE` · `PARCIAL` · `NO CUMPLE` · `NO CONSTA`. Resumen del tipo "4 de 5 excluyentes". Nunca un "85 % compatible".
- **Motivo:** Un porcentaje único finge una precisión que no existe. `NO CONSTA` es la categoría crítica: separa "no lo tienes" de "no lo has escrito en el CV", y la segunda es accionable hoy mismo.
- **Requisito adicional:** Cada veredicto cita la línea literal del anuncio y la del perfil que lo sustentan. Sin cita, no hay veredicto.

### D-007 — Los datos viven fuera del directorio de instalación
- **Fecha:** 2026-08-08
- **Decisión:** `platformdirs` para las rutas (`~/.local/share/...` en Linux, `%LOCALAPPDATA%` en Windows).
- **Motivo:** Convierte "actualizar sin tocar los datos" en un no-problema: se puede borrar la aplicación entera y reinstalar.

### D-008 — Migraciones de esquema, no desacople manual
- **Fecha:** 2026-08-08
- **Decisión:** `PRAGMA user_version` + scripts de migración en orden, dentro de transacción, tras copia de seguridad con marca de tiempo.
- **Motivo:** Son ~50 líneas y cubren el caso completo. Alembic solo si el proyecto crece.

### D-009 — Golden set en lugar de entrenamiento
- **Fecha:** 2026-08-08
- **Decisión:** 20-30 pares anuncio/perfil etiquetados a mano. Se ejecutan cada vez que se toca un prompt o una regla.
- **Motivo:** Es la única forma de saber si un cambio mejora o empeora. Sin esto se avanza a ciegas creyendo que se mejora.
- **Nota:** Si algún día hay contribuciones externas, esto pasa a ser también control de seguridad contra envenenamiento semántico de reglas.

### D-010 — Todo en local, sin telemetría
- **Fecha:** 2026-08-08
- **Decisión:** Ningún dato sale del equipo. Sin cuentas, sin servidor, sin envío automático.
- **Motivo:** Es lo que sostiene todo el planteamiento normativo y de privacidad. Si algún día hay telemetría, será opt-in explícito, desactivada por defecto y con botón de "ver qué se enviaría".

### D-011 — Finalidad declarada: autoevaluación por el propio candidato
- **Fecha:** 2026-08-08
- **Decisión:** El README declara expresamente que la herramienta está destinada a que una persona evalúe su propio perfil, no a que un empleador evalúe candidatos.
- **Motivo:** La clasificación del Anexo III 4(a) del RIA depende de la finalidad prevista, y quien la redacta es el autor. Esta declaración hace más trabajo jurídico que la licencia.
- **Implementación:** Aviso también dentro de la aplicación: orientativa, no transmite resultados a terceros, no sustituye la valoración de un profesional.

### D-012 — Las sugerencias de mejora se anclan a un catálogo cerrado
- **Fecha:** 2026-08-08
- **Decisión:** El LLM redacta, pero el catálogo decide qué se puede recomendar (certificados de profesionalidad, familias profesionales SEPE, formación gratuita verificada).
- **Motivo:** En generación libre el modelo inventa cursos, certificados y academias inexistentes, con aspecto perfectamente creíble.
- **Detalle:** Distinguir carencia salvable (curso de 40 h) de no salvable a corto plazo (un grado, un idioma de cero a C1). Toda sugerencia lleva horizonte temporal.

### D-013 — Las reglas no pueden expresar comportamiento
- **Fecha:** 2026-08-08
- **Decisión:** `yaml.safe_load()` siempre. Nunca `pickle`, nunca `eval`. Esquema estricto con Pydantic. Sin regex desde reglas ajenas, o con timeout.
- **Motivo:** No se trata de validar que una regla sea segura, sino de que no *pueda* expresar nada peligroso. Si una regla solo admite `{campo, operador ∈ conjunto cerrado, valor}`, no hay hueco donde meter código.

### D-014 — PEP 8 con tipado estricto
- **Fecha:** 2026-08-08
- **Decisión:** `snake_case` para variables y funciones, `CapWords` para clases. Anotaciones de tipo obligatorias en todas las firmas. `ruff` para linting y formato, `mypy` en modo estricto.
- **Motivo:** Se buscaba saber siempre qué contiene cada elemento. El tipado verificado por herramienta lo consigue mejor que una convención de nombres, y no puede quedarse desactualizado tras un refactor.
- **Sustituye a:** la propuesta inicial de notación húngara. Ver X-008.

### D-015 — Idioma por audiencia
- **Fecha:** 2026-08-08
- **Decisión:**
  - Código, nombres de archivo y docstrings → **inglés**, estilo Google.
  - README, interfaz y mensajes al usuario → **español**.
  - Glosario de dominio → **bilingüe**, explicando el concepto y no solo la equivalencia.
- **Motivo:** Cada audiencia lee cosas distintas. Los docstrings los lee quien extiende el código; la interfaz la lee un alumno de una academia española.
- **Descartado:** docstrings bilingües en línea. Duplican cada bloque, ensucian el tooltip del IDE y en la práctica una de las dos versiones deja de actualizarse. Ver X-009.
- **Pendiente para más adelante:** Sphinx + autodoc + `sphinx-intl` si algún día se quiere documentación de API en ambos idiomas.
- **Aclaración (2026-08-10, posterior):** se añade `README.en.md` para la audiencia internacional del portfolio. **No es anulación:** el español sigue siendo el canónico y el que se enlaza primero. Ver D-024.

### D-016 — Nombre del proyecto: ShouldIApply
- **Fecha:** 2026-08-08
- **Decisión:** El proyecto se llama **ShouldIApply**.

| Elemento | Nombre |
|---|---|
| Proyecto / repositorio | `ShouldIApply` |
| Distribución en PyPI | `shouldiapply` |
| Paquete de importación | `shouldiapply` |
| Comandos | `shouldiapply` (principal) y `sia` (alias corto) |
| Módulos internos | `snake_case` — `rules_engine.py`, `job_posting.py`… |

- **Motivo:** Es literalmente la pregunta que se hace el usuario. Deja claro de qué lado está la herramienta —refuerza D-011— y no suena a software de cribado de RRHH. Se explica solo, sin necesidad de eslogan.
- **Sobre los nombres de paquete:** PEP 8 permite guiones bajos en **módulos** cuando mejoran la legibilidad, pero los desaconseja en **paquetes**. Por eso el paquete de nivel superior va de una pieza (`shouldiapply`) y los módulos internos sí llevan guiones bajos.
- **Sobre el alias `sia`:** el comando literal está libre. Existe Sia (sia.tech), plataforma de almacenamiento descentralizado, pero sus binarios son `siad` y `siac`. Se registran los dos comandos para que, si `sia` chocara en algún sistema, el nombre completo siga funcionando.
- **Descartados:** *Smart Job Evaluator* ("smart" es relleno y "evaluator" suena a cribado), *Ayudante laboral* (incumple la Regla 11A), *JobSeeker's Helper* ("helper" vacío, apóstrofo problemático), *SiGePro* (nombra el mecanismo, que es la parte más provisional del proyecto), *FitCheck* (resultados de búsqueda contaminados por el argot de moda).
- **Verificación:** Ver I-001.

### D-017 — Arranque de F0: modelos mínimos que crecen con el motor
- **Fecha:** 2026-08-08
- **Decisión:** Empezar por modelos Pydantic **mínimos** (solo los campos que exijan las primeras reglas) y hacerlos crecer a la vez que el motor. Un campo entra en el modelo cuando una regla lo necesita, no antes.
- **Motivo:** Esquiva los dos fallos de los caminos puros. Definir todos los modelos primero es diseñar en abstracto y sobra la mitad; empezar por el motor con `dict` deja a `mypy` sin cobertura y choca de frente con D-014.
- **Punto de partida concreto:** `Requirement`, `JobPosting`, `CandidateProfile`, `Verdict`, `Assessment`, y **una sola regla** (coincidencia exacta de aptitud) con su test en verde.
- **Restricción de diseño:** la distinción excluyente/valorable es de primera clase en el modelo, no un campo opcional añadido después. Ver N-005.
- **Ventaja aprovechable:** `model_json_schema()` genera el esquema JSON desde el propio modelo, así que el prompt de extracción no puede desincronizarse de la estructura de datos.
- **Descartados:** modelos completos primero (diseño en abstracto), motor primero con diccionarios (incompatible con `mypy` estricto). Ver X-010.

### D-018 — Repositorio público desde el inicio
- **Fecha:** 2026-08-09
- **Decisión:** El repositorio de GitHub es **público** desde su creación, con AGPL-3.0 seleccionada en el propio formulario de creación.
- **Motivo:** Mantiene viva la exención del art. 2.12 RIA, que solo cubre licencias libres y de código abierto. Y encaja con el planteamiento FOSS del proyecto.
- **Consecuencia asumida:** se es proveedor a efectos del art. 3.3 desde este momento. Sin obligaciones relevantes mientras el sistema no sea de alto riesgo, que es lo que sostiene D-011.
- **Ventaja aprovechable:** GitHub Actions ofrece minutos ilimitados en repositorios públicos, incluidos runners de Windows, Linux y macOS. Es lo que hará viable D-019.

### D-019 — Alcance de empaquetado por sistema operativo
- **Fecha:** 2026-08-09
- **Decisión:**

| Sistema | Distribución |
|---|---|
| Windows | Instalador empaquetado, con Python y dependencias dentro. **Prioritario.** |
| Linux | Empaquetado opcional. Código fuente (`pipx`) como vía principal. |
| macOS | **Solo código fuente.** Sin binario. |

- **Motivo:** No es una limitación de medios, es de plataforma. En Windows el usuario puede saltarse el aviso de SmartScreen; en macOS, Gatekeeper bloquea de raíz cualquier aplicación sin notarizar, y notarizar exige el Apple Developer Program (99 $/año). Además, el público que necesita el instalador está en Windows: quien usa Linux o macOS sabe ejecutar `pipx install`.
- **Sobre no disponer de un Mac:** GitHub Actions permite compilar y ejecutar `pytest` en runners de macOS sin tener el equipo. El impedimento no es construir, es distribuir.
- **Pendiente de valorar:** firma de código en Windows. Sin firmar, SmartScreen avisará. Los certificados cuestan dinero y la decisión se pospone hasta que haya releases reales.
- **Fase:** no es F0 ni F1. Entra cuando haya algo que empaquetar.

### D-020 — [ANULADA] Las investigaciones no van al repositorio público
- **Fecha:** 2026-08-09
- **Decisión:** Los archivos de `research/` quedan fuera del repositorio público. Se añaden a `.gitignore`.
- **Motivo:** Son material de trabajo interno. Incluirlos lastra el repositorio sin aportar al usuario ni al revisor.
- **Excepción:** se incorporará una investigación concreta si hay una razón que lo justifique.
- **Pendiente:** dónde se respaldan entonces. Dejarlas solo en la carpeta local las deja sin historial ni copia de seguridad. Opciones sobre la mesa: repositorio privado aparte, o carpeta externa con copias propias. Registrado como **T-021**.
- **Sin resolver:** si `BITACORA.md` sigue el mismo criterio o va al repositorio público. Pendiente de decisión del autor.
- **ANULADA el 2026-08-09.** Motivo: el autor decide que la documentación de proceso sí aporta valor público y que git es el mejor respaldo disponible. Sustituida por **D-022**.

### D-021 — Andamiaje: disposición `src/` y linter que aplica las reglas propias
- **Fecha:** 2026-08-09
- **Decisión:** Disposición `src/shouldiapply/` en lugar de plana. `pyproject.toml` con `hatchling`, `ruff`, `mypy` estricto y `pytest`.
- **Motivo de `src/`:** impide que Python importe el paquete desde el directorio de trabajo sin instalarlo, causa habitual del "en mi máquina funciona".
- **Detalle aprovechado:** los conjuntos de reglas `N`, `D` y `ANN` de ruff hacen que el linter exija automáticamente las Reglas 11.B, 11.C y D-014. Las convenciones dejan de depender de la disciplina.
- **Decisiones menores tomadas:** `requires-python = ">=3.11"` (no 3.14, para no excluir usuarios sin ganar nada); dependencias limitadas a `pydantic` y `pyyaml` en F0; comandos `shouldiapply` y `sia` comentados hasta que exista `cli.py`.
- **VS Code:** `.vscode/settings.json` y `extensions.json` se versionan; el resto de `.vscode/` se ignora.

### D-022 — La documentación de proceso se versiona en `docs/`
- **Fecha:** 2026-08-09
- **Decisión:** La bitácora y las investigaciones entran en el repositorio público, dentro de `docs/`, agrupadas por tipo:

```
docs/
├── BITACORA.md
├── research/       # Investigaciones propias (I-###)
└── reference/      # Fichas de fuentes externas de consulta
```

- **Anula a:** D-020, que las dejaba fuera por considerarlas lastre.
- **Motivo del cambio:** son la parte de más valor para el portfolio, no peso muerto (ver N-011). Y git resuelve de paso el respaldo, que D-020 dejaba sin resolver.
- **Consecuencia:** se retira `research/` del `.gitignore`. T-021 y T-022 quedan cerradas.
- **Restricción nueva:** `reference/` no admite copias de documentos ajenos sin licencia que lo permita. Se guardan fichas con enlace, resumen y fecha de consulta. Mismo criterio que N-003.
- **Aviso asumido:** la bitácora es ahora pública. Conviene revisar antes de cada `push` que no se ha colado nada personal.
- **Nombre `docs/` y no `documentation/`:** es la convención dominante y la ruta por defecto de Sphinx, MkDocs y GitHub Pages.

### D-023 — La evidencia es obligatoria a nivel de modelo, no de convención
- **Fecha:** 2026-08-09
- **Decisión:** `Verdict` rechaza construirse si un veredicto `MET` o `PARTIAL` no trae `profile_evidence`, y si un `NOT_STATED` sí la trae. Validador de Pydantic, no comentario.
- **Motivo:** D-006 dice "sin cita, no hay veredicto". Dejarlo en convención significa que algún día se incumple sin que nadie se entere. Como validador, es imposible.
- **Detalle:** los modelos son `frozen=True`. Fluyen entre capas sin que nadie pueda mutarlos por el camino.
- **Nota:** la normalización de texto ocurre en la validación del modelo, no en el motor. Así el motor solo ve valores ya comparables y no puede olvidarse de normalizar.

### D-024 — Las versiones en inglés son instantáneas, no copias mantenidas
- **Fecha:** 2026-08-10
- **Decisión:** `README.en.md` y `docs/PROJECT-LOG.md` existen, pero el español es el original. La versión inglesa se regenera **a petición**, no se edita en paralelo.
- **Motivo:** es exactamente el fallo que motivó X-009. Dos documentos editados a mano divergen, y la bitácora crece cada sesión. Mantener 540 líneas por duplicado garantiza que una quede desactualizada sin que nadie se entere.
- **Implementación:** aviso dentro del propio `PROJECT-LOG.md` diciendo que es una traducción, cuál es el canónico, y que si discrepan gana el español. Así el lector sabe qué está leyendo.
- **Consecuencia:** el coste de la versión inglesa es cero hasta que se pide. No hay trabajo recurrente por sesión.
- **Nombre del archivo:** `PROJECT-LOG.md` y no `BITACORA.en.md`, porque la Regla 11A pide nombres de archivo en inglés y el original conserva su nombre por D-022.

---

## 4. Anotaciones

- **N-001 — `.gitignore` desde el primer commit, no después.** La base SQLite contendrá CV completo, historial laboral, expectativas salariales, ofertas aplicadas y rechazos. Git no olvida y limpiar el historial luego es un dolor.
- **N-002 — Fixtures sintéticos para demos y tests.** Un "Juan Ejemplo" con CV inventado. Nada de datos personales en las capturas del README.
- **N-003 — No versionar anuncios reales importados.** Tienen su propio copyright, aunque el riesgo sea teórico.
- **N-004 — Licencias de librerías.** pdfplumber (MIT) y pypdf (BSD) sin problema. PyMuPDF es AGPL: compatible ahora que el proyecto también lo es, pero conviene tenerlo consciente. PaddleOCR es Apache 2.0.
- **N-005 — Excluyente vs. valorable es la extracción de mayor valor del proyecto.** Los anuncios españoles mezclan "imprescindible", "requisitos mínimos", "se valorará" y "deseable", y a veces cuelan un excluyente real en la sección de valorables. Sin esa distinción, cualquier resultado es ruido. Aquí es donde falla casi toda implementación ingenua.
- **N-006 — El parseador de respuesta pegada tiene que ser tolerante.** Los modelos meten preámbulos, bloques markdown y comentarios. Extraer el primer bloque JSON válido e ignorar el resto. Mensaje de error legible, no un stack trace.
- **N-007 — Registrar qué motor generó cada evaluación** y mostrarlo en el informe. Honesto de cara al usuario y útil para saber qué modelos funcionan bien con los prompts.
- **N-008 — Evaluar también el anuncio, no solo al candidato.** Un anuncio con 22 requisitos no significa que el candidato no encaje: significa que no encaja nadie. Reutilizar el catálogo de red flags.
- **N-009 — Recomendación de CV.** Hay tres CVs orientados. La herramienta puede indicar cuál de los tres enviar y qué línea concreta falta para cubrir un `NO CONSTA`.
- **N-010 — Hardware de los usuarios.** El modelo local exige recursos que muchos equipos no tienen. Es la razón principal de D-004.
- **N-012 — El correo va dentro de cada commit, para siempre.** Si `git` se configura con el correo real, queda incrustado en el historial público y es rastreable. Usar el `noreply` de GitHub (*Settings → Emails*). Cambiarlo después no reescribe lo ya hecho.
- **N-013 — Python 3.14: dependencias de F0 y F1 verificadas.** Comprobado el 2026-08-09 contra la API de PyPI: `pydantic-core`, `pyyaml` y `mypy` tienen wheel `cp314`; `ruff` distribuye binario independiente del ABI; `pydantic`, `pytest`, `platformdirs`, `pdfplumber`, `pypdf`, `typer` y `rich` son Python puro. **No verificado:** PaddleOCR ni PyMuPDF, que son de F2.
- **N-011 — Valor de portfolio.** La sección de decisiones de diseño del README pesa más que el código, y en especial explicar **por qué se descartó el fine-tuning**. Explicar por qué no se hizo algo demuestra criterio; implementar demuestra ejecución. Lo primero escasea más.
- **N-015 — OneDrive y el Escritorio en Windows.** `Desktop` suele estar sincronizado con OneDrive. Un `.venv` son miles de archivos pequeños: sincronizarlos provoca bloqueos y lentitud. El proyecto debe vivir fuera de carpetas sincronizadas.
- **N-016 — La bitácora hay que subirla a mano.** Los archivos de la memoria del proyecto son copias de solo lectura para el asistente: sus ediciones no vuelven solas. Tras cada sesión, sustituir el archivo en la memoria del proyecto o la siguiente sesión partirá de una versión vieja.
- **N-014 — Zona franca en el repositorio.** Las carpetas `local/`, `scratch/` y `private/` están en `.gitignore`. Ahí van los CVs y anuncios reales durante las pruebas, para no tener que pensarlo cada vez.

---

## 5. Descartado (y por qué)

> Sección propuesta. Sirve para no volver a discutir en tres meses algo ya resuelto, y es material directo para el README.

### X-001 — Fine-tuning del modelo
- **Motivo:** Enseña formato y estilo, no criterio. Requiere cientos de pares etiquetados que no existen, y crearlos sería el 90 % del proyecto. Con pocos ejemplos se sobreajusta y empeora.
- **Alternativa adoptada:** D-003 + D-009.
- **Condición de reapertura:** ~300-500 pares corregidos acumulados. Por eso se guarda cada evaluación **y su corrección humana** desde el día uno, mediante promoción en dos fases (corrección cruda en la BD personal → lección generalizable y anónima promovida a la base de conocimiento).

### X-002 — API en la nube como modo por defecto
- **Motivo:** Serían CVs de otras personas saliendo hacia un tercero. El diseño local no es preferencia técnica: sostiene todo el planteamiento.
- **Alternativa adoptada:** D-004.

### X-003 — Repositorio propio de dependencias
- **Motivo:** PyPI ya cumple esa función, con su infraestructura de verificación. `requirements.txt` con versiones fijadas y hashes.

### X-004 — Autoactualizador
- **Motivo:** Necesita firma criptográfica, verificación previa a la ejecución, protección contra downgrade y recuperación de actualización a medias. Es un proyecto en sí mismo, y la única pieza donde un fallo propio se convierte en problema de seguridad ajeno.
- **Sustituto:** `git pull` o descargar la release de GitHub. Manual y visible.
- **Condición de reapertura:** usuarios reales que no sepan hacer `git pull`.

### X-005 — Puntuación porcentual única
- **Motivo:** Precisión fingida. Ver D-006.

### X-006 — Licencia no comercial
- **Motivo:** No es licencia libre ni de código abierto, lo que eliminaría la exención del art. 2.12 RIA. Además bloquearía usos legítimos.
- **Sustituida por:** D-005.

### X-007 — Sincronización automática de reglas entre instalaciones
- **Motivo:** Es literalmente una puerta trasera. Si algún día hay reglas compartidas, será por pull request con revisión humana, como las listas de filtros de uBlock o las reglas Sigma.

### X-008 — Notación húngara en nombres de variables
- **Motivo:** Choca con PEP 8 (que reserva CamelCase para clases), duplica lo que ya dicen las anotaciones de tipo, puede quedarse mintiendo tras un refactor sin que nada avise, y los linters la marcan por defecto. El problema mayor: los nombres de campo de un modelo Pydantic son las claves del YAML, así que la notación se filtraría a los ficheros de reglas, que según D-003 deben ser legibles y compartibles.
- **Sustituida por:** D-014.

### X-009 — Docstrings bilingües en línea
- **Motivo:** Duplican cada bloque, ensucian el tooltip del IDE y obligan a editar dos veces. En la práctica una versión se queda sin actualizar y acaban contradiciéndose, que es peor que tenerlos en un solo idioma.
- **Sustituida por:** D-015.

### X-010 — Motor de reglas sobre diccionarios sin tipar
- **Motivo:** Sin modelos, `mypy` no cubre nada: una clave mal escrita en un sitio y bien en otro pasa desapercibida. Incompatible con el modo estricto que exige D-014.
- **Sustituida por:** D-017.

## 5.1 Propuestas abiertas

> Ideas registradas conforme a la Regla 9: entran aquí, no en el código.

### PROP-001 — Reescribir el programa en Rust
- **Fecha:** 2026-08-10
- **Planteamiento:** compilar a binario nativo para Windows y Linux, buscando rapidez, menos memoria y distribución más simple.
- **Estado:** DESCARTADA POR AHORA, no cerrada.
- **Lo que no aporta:** velocidad. El cuello de botella no es Python: es el usuario leyendo, la llamada al LLM y la extracción de PDF u OCR. El motor de reglas compara veinte requisitos contra cincuenta aptitudes en microsegundos. Optimizarlo es invisible. Lo mismo con la memoria: ~60 MB frente a ~5 MB no se nota en una herramienta de uso ocasional.
- **Lo que sí aportaría:** distribución. Binario de 5-15 MB frente a 40-80 MB de PyInstaller, arranque instantáneo, sin runtime y menos falsos positivos de antivirus.
- **Lo que costaría:** `serde`, `rusqlite` y `serde_yaml` cubren F0 y F1 sin problema, pero **[SUPUESTO, sin verificar]** Rust no tiene equivalentes maduros de pdfplumber ni PaddleOCR, que son de F2. Y la curva de aprendizaje convertiría el proyecto en "aprender Rust" antes de llegar a F1.
- **Corrección de premisa:** no hace falta un Mac para compilar Rust para macOS. El impedimento sigue siendo la notarización, no la compilación. Ver D-019.
- **Alternativa intermedia a evaluar antes:** **Nuitka**, que compila Python a C y produce binario real. Menos peso y mejor arranque que PyInstaller, sin cambiar de lenguaje.
- **Detalle aprovechable si algún día se reabre:** D-001 aísla el motor determinista, así que se podría portar **solo el motor** a Rust y llamarlo con PyO3, sin tocar el resto. Aunque es precisamente la parte que menos lo necesita.
- **Condición de reapertura:** que el instalador de Windows resulte inaceptable en la práctica **y** que Nuitka no lo resuelva.

---

## 6. Marco normativo y licencia

> Sección propuesta. Referencias consolidadas para no tener que rebuscarlas.
> **No es asesoramiento legal.** Verificar antes de dar nada por sentado, especialmente por el paquete "Digital Omnibus" en discusión, que podría condicionar los plazos del régimen de alto riesgo.

| Referencia | Contenido | Relevancia |
|---|---|---|
| Reglamento (UE) 2024/1689, art. 2.10 | Exclusión: uso personal no profesional por personas físicas | Cubre al usuario final |
| Art. 2.12 | Exclusión: licencias libres y de código abierto, salvo alto riesgo | Motivo de D-005 |
| Art. 3.3 | Definición de proveedor; incluye puesta a disposición gratuita | Se es proveedor desde que el repo es público |
| Art. 6.2 | Clasificación de alto riesgo por remisión al Anexo III | |
| Anexo III, punto 4, letra a) | Reclutamiento, selección y evaluación de candidatos | La finalidad declarada busca quedar fuera de aquí |
| — | Obligaciones plenas de alto riesgo desde el 2 de agosto de 2026 | |
| AGPL-3.0, secciones 15 y 16 | Exención de garantía y limitación de responsabilidad | Ya cubre el disclaimer |

**Nota:** una limitación de responsabilidad no puede excluir la responsabilidad frente a consumidores en la UE por dolo o negligencia grave. Irrelevante en la práctica para este proyecto, pero no redactarla como si blindara del todo.

**Línea que no se cruza:** el resultado no sale del equipo del usuario. Si alguien de una organización llega a ver los informes, o una agencia de colocación los usa para decidir a quién manda a qué oferta, cambia la clasificación entera.

---

## 7. Glosario

> Sección propuesta. Términos que ya se confundieron una vez.

| Término | Qué es aquí | Qué **no** es |
|---|---|---|
| **Base de conocimiento** | Reglas, equivalencias, rúbricas y catálogos en YAML. Conocimiento declarativo, versionable y diffable. | No es "entrenamiento". No hay pesos de modelo. |
| **Código de la aplicación** | Python y dependencias. Se reemplaza al actualizar, sin datos dentro. | No es "runtime" (que significa "en tiempo de ejecución"). |
| **Datos personales** | CV, perfil, anuncios, historial de evaluaciones. Nunca salen del equipo. | |
| **Proveedor** (RIA) | Quien desarrolla y pone a disposición el sistema, aunque sea gratis. | |
| **Responsable del despliegue** (RIA) | Quien lo ejecuta bajo su autoridad. Aquí, el propio usuario. | |
| **Excluyente / valorable** | Requisito imprescindible vs. mérito puntuable. | |
| **Golden set** | Pares anuncio/perfil etiquetados a mano que sirven de referencia. | No es un conjunto de entrenamiento. |
| **Promoción en dos fases** | Corrección cruda con contexto personal → lección generalizable anónima. | |

### 7.1 Glosario de dominio ES → EN

> Se fija **antes** de escribir la primera línea de código, para que el mismo concepto no acabe con dos nombres distintos en dos módulos.
> La columna de explicación es la que de verdad sirve a alguien de fuera de España: traducir la palabra no transmite el concepto.

| Español | Identificador en código | Qué es |
|---------|------------------------|--------|
| Oferta de empleo / anuncio | `job_posting` | El texto publicado por la empresa. |
| Perfil laboral / ficha del trabajador | `candidate_profile` | Datos estructurados de la persona. |
| Requisito excluyente | `mandatory_requirement` | Imprescindible. Si no se cumple, queda descartado. |
| Requisito valorable | `desirable_requirement` | Mérito que puntúa, pero no descarta. En los anuncios aparece como "se valorará" o "deseable". |
| Evaluación | `assessment` | Resultado de comparar perfil y oferta. |
| Veredicto | `verdict` | Estado de un requisito concreto. |
| Cumple / Parcial / No cumple / No consta | `MET` / `PARTIAL` / `UNMET` / `NOT_STATED` | `NOT_STATED` = el dato no aparece en el perfil, distinto de no tenerlo. |
| Carencia | `gap` | Diferencia entre lo exigido y lo aportado. |
| Señal de alarma | `red_flag` | Indicio de oferta problemática. |
| Base de conocimiento | `knowledge_base` | Reglas y catálogos en YAML. |
| Motor de reglas | `rules_engine` | Capa determinista que emite el veredicto. |
| Catálogo de mejoras | `improvement_catalog` | Conjunto cerrado de formaciones recomendables (ver D-012). |
| Horizonte temporal | `time_horizon` | Cuánto se tarda en salvar una carencia. |
| Certificado de profesionalidad | `vocational_certificate` | Título oficial español que acredita una cualificación profesional, expedido en el marco del SEPE. **No tiene equivalente directo fuera de España.** |
| Familia profesional | `occupational_family` | Agrupación oficial de cualificaciones por sector en el catálogo español. |
| Agencia de colocación | `placement_agency` | Entidad autorizada para intermediación laboral. Regulada; ver sección 6. |

---

## 8. Deuda técnica conocida

> Sección propuesta. Cosas hechas deliberadamente rápido, para revisar más adelante. Distinto de una tarea pendiente: esto ya funciona, pero no como debería.

*(sin entradas todavía)*

<!--
### DT-001 — Título
- **Fecha:** AAAA-MM-DD
- **Qué se hizo rápido:**
- **Cómo debería estar:**
- **Qué lo dispara:** (condición que obliga a arreglarlo)
- **Coste estimado de arreglarlo:**
-->

---

## 9. Investigaciones

> Índice de las investigaciones realizadas. El contenido vive en su propio markdown; aquí solo queda el registro de qué se pidió, por qué y dónde está.
>
> **Nombres cortos y descriptivos.** Formato de archivo: `docs/research/I-###-short-name.md`

| ID | Nombre | Qué se solicita | Por qué | Archivo | Fecha | Estado |
|----|--------|-----------------|---------|---------|-------|--------|
| I-001 | Name availability | Comprobar si `ShouldIApply` está ocupado como paquete, repositorio o marca registrada | T-001 no se podía cerrar sin saber si el nombre estaba libre; cambiarlo después obliga a renombrar paquete, comandos y repositorio | `docs/research/I-001-name-availability.md` | 2026-08-08 | COMPLETADA |

**Estados:** `SOLICITADA` · `EN CURSO` · `COMPLETADA` · `DESCARTADA` · `CADUCADA`

### Estructura de cada archivo de investigación

```markdown
# I-### — Nombre corto

- **Solicitada:** AAAA-MM-DD
- **Motivo:** qué decisión o tarea depende de esto
- **Pregunta concreta:** una sola, formulada sin ambigüedad
- **Estado:** ...
- **Revisar antes de:** AAAA-MM-DD  ← ver nota sobre caducidad
- **Relacionada con:** T-###, D-###

## Conclusión
(Lo que se responde a la pregunta, en tres líneas o menos.)

## Hallazgos
Cada afirmación marcada con su naturaleza:
- **[VERIFICADO]** — con fuente citada y enlace.
- **[INFERIDO]** — deducido de datos verificados; se explica el razonamiento.
- **[SUPUESTO]** — sin fuente disponible. Marcado en mayúsculas, según la Regla 3.

## Fuentes
| # | Fuente | Fecha de publicación | Fecha de consulta | Fiabilidad |

## Lo que no se pudo averiguar
(Sección obligatoria. Un hueco conocido vale más que un hueco olvidado.)
```

### Nota sobre caducidad

Parte del material de este proyecto es normativo y está en movimiento (Digital Omnibus, guías de la Comisión, plazos del régimen de alto riesgo). Una investigación de agosto de 2026 sobre eso puede estar desfasada en diciembre.

Por eso cada investigación lleva **fecha de realización** y **fecha de revisión**. Al consultarla pasada esa fecha, se marca `CADUCADA` y se rehace, en lugar de darla por buena.

---

## Registro de versiones

| Versión | Fecha | Cambios |
|---------|-------|---------|
| — | — | Sin releases todavía |
