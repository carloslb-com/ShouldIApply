# I-001 — Name availability

- **Solicitada:** 2026-08-08
- **Motivo:** Cerrar T-001. Cambiar el nombre después de empezar obliga a renombrar paquete, comandos, repositorio e imports.
- **Pregunta concreta:** ¿Está `ShouldIApply` ocupado como paquete de PyPI, como repositorio de GitHub o como marca registrada?
- **Estado:** COMPLETADA (con un hueco conocido, ver más abajo)
- **Revisar antes de:** 2026-09-08 — solo si para entonces sigue sin resolverse T-017.
- **Relacionada con:** T-001, T-017, D-016

---

## Conclusión

El nombre está libre en PyPI, en GitHub y en los registros de marca consultados. **Queda pendiente la comprobación en EUIPO**, que no estaba operativa en el momento de la consulta.

---

## Hallazgos

### PyPI

**[VERIFICADO]** — Consulta directa a `https://pypi.org/pypi/{nombre}/json`, código de respuesta HTTP.

| Nombre | Respuesta | Estado |
|---|---|---|
| `shouldiapply` | 404 | Libre |
| `should-i-apply` | 404 | Libre |
| `sia` | 404 | Libre |
| `siapply` | 404 | Libre |

### GitHub

**[VERIFICADO]** — Consulta a la API de búsqueda de repositorios y al endpoint de usuarios.

- Tres repositorios con el nombre en su título: `thuloj/ShouldIApply`, `ibrahimabid276/ShouldIApply`, `matanmazor/shouldiapplyforthisthing`.
- **Los tres tienen cero estrellas.** Proyectos personales sin actividad relevante.
- El usuario/organización `shouldiapply` devuelve 404: está libre.

### Producto o plataforma con ese nombre

**[INFERIDO]** — Las búsquedas web sobre "ShouldIApply" no devolvieron ningún producto, sitio ni plataforma que use ese nombre; solo contenido genérico sobre portales de empleo. La ausencia de resultados no es prueba concluyente de inexistencia, pero sí indica que ningún producto relevante domina el término.

**Efecto secundario positivo:** es una cadena de búsqueda muy limpia. Nada la contamina, al contrario de lo que ocurría con la alternativa *FitCheck*, cuyo término coincide con un argot popular en redes sociales.

### Marcas registradas

**[VERIFICADO por el autor]** — Consultas realizadas por Carlos el 2026-08-08:

| Registro | Resultado |
|---|---|
| TMView | Disponible |
| OEPM (España) | Disponible |
| EUIPO | **No consultado** — servicio no operativo en ese momento |

### Colisión del alias `sia`

**[VERIFICADO]** — Existe **Sia** (sia.tech), plataforma de almacenamiento descentralizado basada en blockchain. Sus binarios son `siad` (demonio) y `siac` (cliente de línea de órdenes), **no `sia` a secas**. También existe un backend llamado `sia` en rclone, pero no genera un ejecutable.

**[INFERIDO]** — El comando literal `sia` no está ocupado por ningún binario conocido. El riesgo no es técnico sino de asociación: SIA es un acrónimo saturado (la cantante, Singapore Airlines por su código IATA, la Security Industry Authority británica).

**Mitigación adoptada:** registrar los dos comandos, `shouldiapply` como principal y `sia` como alias. Ver D-016.

---

## Fuentes

| # | Fuente | Método | Fecha de consulta | Fiabilidad |
|---|--------|--------|-------------------|------------|
| 1 | PyPI JSON API | Consulta directa por HTTP | 2026-08-08 | Alta — dato autoritativo |
| 2 | GitHub REST API | Consulta directa por HTTP | 2026-08-08 | Alta — dato autoritativo |
| 3 | Búsqueda web general | Motor de búsqueda | 2026-08-08 | Media — ausencia no concluyente |
| 4 | TMView | Consulta del autor | 2026-08-08 | Alta |
| 5 | OEPM | Consulta del autor | 2026-08-08 | Alta |
| 6 | Documentación de Sia y rclone | Búsqueda web | 2026-08-08 | Alta |

---

## Lo que no se pudo averiguar

1. **EUIPO.** El servicio no estaba operativo. Es la única verificación de marca que falta. Registrada como **T-017**.
   *Riesgo estimado:* bajo. TMView agrega datos de múltiples oficinas, incluida la EUIPO, así que es probable que ya cubriera esa base — pero **esto es una suposición, no un dato verificado**, y conviene confirmarlo.

2. **Dominios.** No se comprobó `shouldiapply.com` ni variantes. No se consideró necesario: la distribución prevista es por enlace de GitHub.

3. **Marcas fuera de la UE.** No se consultaron registros de terceros países. Para un proyecto AGPL sin ánimo de lucro y de alcance español, el riesgo se considera despreciable — **valoración subjetiva, no verificada**.
