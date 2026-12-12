---
description: >
  Prepara la postura y los escritos del responsable en procedimientos ante la
  Secretaría Anticorrupción y Buen Gobierno conforme a la LFPDPPP 2025 —
  procedimiento de protección de derechos (Arts. 40-53), verificación
  (Arts. 54-55) e imposición de sanciones (Arts. 56-61), incluida la
  conciliación (Art. 49). Para sujetos obligados del sector público, recurso de
  revisión bajo la LGPDPPSO 2025. Calcula plazos e identifica defensas.
argument-hint: "[--tipo proteccion-derechos|verificacion|sanciones|recurso-revision]"
---

# /procedimiento-proteccion-datos

## Marco vigente — leer antes de todo

- **El INAI se extinguió.** El Decreto publicado en el DOF el 20 de marzo de 2025 (edición vespertina) expidió una nueva Ley Federal de Protección de Datos Personales en Posesión de los Particulares (LFPDPPP), abrogó la LFPDPPP del 5 de julio de 2010 y la LGPDPPSO de 2017, y expidió una nueva Ley General de Protección de Datos Personales en Posesión de Sujetos Obligados (LGPDPPSO). `[settled — last confirmed 2026-12-12]`
- **Autoridad para particulares:** la Secretaría Anticorrupción y Buen Gobierno ("la Secretaría", Art. 2 Fr. XV LFPDPPP). Conoce y resuelve los procedimientos de protección de derechos y de verificación e impone sanciones (Art. 39 Fr. VI). `[settled — last confirmed 2026-12-12]`
- **Menciones al INAI en otras normas** se entienden hechas al ente que adquirió la atribución (transitorio Cuarto del Decreto). Los asuntos en trámite ante el INAI pasaron a la Secretaría. `[settled — last confirmed 2026-12-12]`
- **Impugnación:** contra las resoluciones de la Secretaría procede **juicio de amparo** ante jueces y tribunales especializados (Art. 51 LFPDPPP). Ya no hay juicio de nulidad ante el TFJA para estas resoluciones. `[settled — last confirmed 2026-12-12]`
- **Días:** la LFPDPPP define "días" como días hábiles (Art. 2 Fr. VIII). El calendario de días inhábiles de la Secretaría debe confirmarse para cada cómputo. `[verificar]`
- **Reglamento:** el Reglamento de la LFPDPPP (DOF 21-12-2011) no fue abrogado expresamente; el transitorio Décimo Segundo ordenó adecuarlo en 90 días y no se localizó un reglamento nuevo. Varios artículos de la Ley remiten al Reglamento (identidad del titular, conciliación, verificación, sanciones). Cualquier regla tomada del Reglamento de 2011 se marca `[verificar]` — su aplicabilidad bajo la ley de 2025 es incierta.

## Cuándo se ejecuta

El responsable recibió una notificación de la Secretaría (traslado de una solicitud de protección de datos presentada por un titular, inicio de un procedimiento de verificación o de imposición de sanciones), o necesita evaluar su exposición. El skill clasifica el procedimiento, calcula plazos, identifica defensas y redacta la respuesta.

## Instrucciones

### 1. Leer el perfil de práctica

Leer `~/.claude/plugins/config/claude-for-legal/privacidad-legal-mexico/CLAUDE.md`. Extraer:
- Tipo de responsable (sector privado / público) — determina la ley aplicable (LFPDPPP o LGPDPPSO) y la vía
- Sector o industria — factores que la Secretaría puede ponderar al fundar y motivar sanciones (Art. 60)
- Historial de procedimientos (folio y tipo)
- Despacho externo designado para procedimientos y amparo

Si el perfil no existe, continuar con advertencia: "Sin perfil de práctica configurado — responderé con el marco general. Para análisis calibrado a tu organización, ejecuta `/privacidad-legal-mexico:cold-start-interview`."

### 2. Clasificar el procedimiento

Si `--tipo` no fue especificado, preguntar: "¿Qué notificación recibiste de la Secretaría Anticorrupción y Buen Gobierno? Puedes pegar el encabezado del oficio o describirme el procedimiento."

Si el oficio está emitido por el INAI con fecha anterior al 21 de marzo de 2025, tratarlo como asunto heredado: identificar en qué etapa quedó y confirmar ante la Secretaría quién lo sustancia y bajo qué reglas. `[review: régimen aplicable a asuntos iniciados antes del Decreto]`

#### A. Procedimiento de protección de derechos (Arts. 40-53 LFPDPPP) `[settled — last confirmed 2026-12-12]`

Lo inicia el titular o su representante cuando el responsable negó, no respondió o respondió deficientemente una solicitud ARCO.
- **Plazo del titular:** 15 días siguientes a que se le comunicó la respuesta; si no hubo respuesta, desde que venció el plazo del responsable (Art. 40).
- **Traslado al responsable:** 15 días para emitir respuesta, ofrecer pruebas y manifestar lo que a su derecho convenga (Art. 40). Concluido el desahogo de pruebas, alegatos dentro de 5 días.
- **Falta de respuesta ARCO:** si la solicitud se presentó por omisión del responsable, la Secretaría da vista para que en no más de 10 días acredite haber respondido o responda (Art. 50).
- **Resolución:** plazo máximo de 50 días desde la presentación de la solicitud, ampliable una vez por un periodo igual (Art. 42).
- **Si la resolución es favorable al titular:** el responsable debe hacer efectivo el derecho en 10 días (o el plazo mayor que fije la resolución) y dar cuenta por escrito a la Secretaría dentro de los 10 días siguientes (Art. 43).
- **Conciliación:** la Secretaría puede buscarla en cualquier momento; el acuerdo es vinculante y deja sin materia la solicitud (Art. 49). El procedimiento de conciliación remite al Reglamento `[verificar]`.
- **Estrategia:** demostrar que la respuesta ARCO fue oportuna, completa y correcta, o que aplica una causa legal de negativa (Art. 33) o de no cancelación (Art. 25).

#### B. Procedimiento de verificación (Arts. 54-55 LFPDPPP) `[settled — last confirmed 2026-12-12]`

La Secretaría verifica el cumplimiento de oficio o a petición de parte. De oficio procede cuando se incumplen resoluciones de protección de derechos o se presume fundada y motivadamente una violación (Art. 54). La Secretaría tiene acceso a la información y documentación que considere necesaria (Art. 55). Forma, términos y plazos: Reglamento `[verificar]`.
- **Estrategia:** colaborar, documentar el cumplimiento y la buena fe, y delimitar la información entregada al objeto de la resolución que motiva la verificación.

#### C. Procedimiento de imposición de sanciones (Arts. 56-57 LFPDPPP) `[settled — last confirmed 2026-12-12]`

Se inicia si, en un procedimiento de protección de derechos o de verificación, la Secretaría advierte un presunto incumplimiento (Art. 56).
- **Plazo del presunto infractor:** 15 días desde la notificación para rendir pruebas y manifestar por escrito; alegatos dentro de 5 días tras el desahogo (Art. 57).
- **Resolución:** dentro de 50 días desde el inicio del procedimiento, ampliable una vez por un periodo igual (Art. 57).

#### D. Sector público — recurso de revisión (LGPDPPSO 2025) `[settled — last confirmed 2026-12-12]`

Si el responsable es un sujeto obligado, la vía es el recurso de revisión ante la Secretaría o la Autoridad garante que corresponda (Art. 86 LGPDPPSO), dentro de 15 días desde la notificación de la respuesta, o desde el vencimiento del plazo si no hubo respuesta (Art. 95). Las resoluciones son vinculantes, definitivas e inatacables para los responsables; los titulares pueden impugnarlas por amparo (Art. 107 LGPDPPSO). Ya no existe recurso de inconformidad ante un organismo nacional.

### 3. Extracción de hechos del expediente

| Elemento del expediente | Valor |
|---|---|
| Número de expediente / folio de la Secretaría | |
| Fecha de notificación al responsable | |
| Tipo de procedimiento | Protección de derechos / Verificación / Sanciones / Recurso de revisión |
| Nombre del titular (si aplica) | |
| Derecho ejercido en la solicitud ARCO original | Acceso / Rectificación / Cancelación / Oposición |
| Fecha de la solicitud ARCO original | |
| ¿El responsable respondió? | Sí (fecha: ) / No / Extemporáneamente |
| Contenido de la respuesta del responsable | |
| Argumentos del titular | |
| Preceptos que la Secretaría estima vulnerados | |

### 4. Análisis de defensas

**Defensas procedimentales — verificar primero:**

- ¿La solicitud de protección de datos se presentó dentro de los 15 días del Art. 40? Si es extemporánea, procede el desechamiento (Art. 47 Fr. VI). `[settled — last confirmed 2026-12-12]`
- ¿El titular o su representante acreditaron identidad y personalidad (Art. 47 Fr. II)? La forma de acreditarla remite al Reglamento `[verificar]`.
- ¿Hay otro medio de defensa en trámite ante tribunales contra el mismo acto (Art. 47 Fr. IV)?
- ¿La Secretaría ya resolvió en definitiva contra el mismo acto y recurrente (Art. 47 Fr. III)?
- ¿La solicitud ARCO original reunió los requisitos del Art. 28?
- ¿El responsable respondió en el plazo de 20 días del Art. 31 (o en la ampliación)?

**Defensas de fondo — causas legales de negativa:**

| Fundamento | Supuesto | ¿Aplica? | Evidencia |
|---|---|---|---|
| Art. 33 Fr. I | Titular o representante no acreditados | `[review]` | |
| Art. 33 Fr. II | Los datos no están en posesión del responsable | `[review]` | |
| Art. 33 Fr. III | Se lesionan derechos de un tercero | `[review]` | |
| Art. 33 Fr. IV | Impedimento legal o resolución de autoridad competente | `[review]` | |
| Art. 33 Fr. V | La rectificación, cancelación u oposición ya se realizó | `[review]` | |
| Art. 25 Fr. I-VII | No obligación de cancelar (contrato, disposición legal, actuaciones judiciales o fiscales, interés del titular, interés público, obligación del titular, salud) | `[review]` | |
| Art. 26, último párrafo | Oposición improcedente si el tratamiento es necesario para cumplir una obligación legal | `[review]` | |

`[settled — last confirmed 2026-12-12]` para el texto de los artículos. La determinación de si cada supuesto aplica es un juicio del abogado: marcar cada fila con `[review]`.

### 5. Estructura del escrito de respuesta

1. **Encabezado:** Secretaría Anticorrupción y Buen Gobierno (unidad que tramita, según el oficio), número de expediente, datos del responsable, domicilio para notificaciones.
2. **Hechos:** narración cronológica — solicitud ARCO, respuesta, contenido, argumentos del titular.
3. **Derecho:** defensas procedimentales primero; de fondo en subsidio; cada causa con artículo y fracción.
4. **Pruebas:** acuse de la solicitud ARCO, respuesta enviada, evidencia de cumplimiento o de la causa legal.
5. **Puntos petitorios:** desechamiento o sobreseimiento (Arts. 47-48), o confirmación de la respuesta del responsable (Art. 46). Valorar si conviene proponer conciliación (Art. 49).

Marcar con `[review]` cada argumento que dependa de hechos no confirmados o de criterios discrecionales de la Secretaría.

### 6. Calendario de plazos

| Evento | Fecha | Fundamento |
|---|---|---|
| Notificación al responsable | | |
| Vence respuesta, pruebas y manifestaciones (15 días) | | Art. 40 / Art. 57 `[review: confirmar días inhábiles de la Secretaría]` |
| Vence vista por falta de respuesta ARCO (10 días) | | Art. 50 |
| Plazo máximo de resolución (50 días, ampliable) | | Art. 42 / Art. 57 |
| Cumplimiento de resolución favorable al titular (10 días) e informe (10 días) | | Art. 43 |
| Amparo contra la resolución | | Art. 51 LFPDPPP — plazo conforme a la Ley de Amparo `[verificar]` |

**REGLA DURA:** los plazos de la LFPDPPP se computan en días hábiles (Art. 2 Fr. VIII). Confirmar el calendario de días inhábiles publicado por la Secretaría antes de dar por buena una fecha. Un plazo vencido normalmente significa perder el argumento sin importar el fondo.

### 7. Exposición a sanciones (Arts. 58-60 LFPDPPP) `[settled — last confirmed 2026-12-12]`

- **Apercibimiento** para atender la solicitud del titular: infracción de la Fr. I del Art. 58 (incumplir una solicitud ARCO sin razón fundada) — Art. 59 Fr. I.
- **Multa de 100 a 160,000 veces la UMA:** infracciones de las Frs. II a VII del Art. 58 — Art. 59 Fr. II.
- **Multa de 200 a 320,000 veces la UMA:** infracciones de las Frs. VIII a XVIII del Art. 58 — Art. 59 Fr. III.
- **Multa adicional de 100 a 320,000 veces la UMA** por infracciones reiteradas — Art. 59 Fr. IV.
- **Datos sensibles:** las sanciones pueden incrementarse hasta por dos veces los montos — Art. 59, último párrafo.
- **Factores (Art. 60):** naturaleza del dato, notoria improcedencia de la negativa, carácter intencional o no, capacidad económica del responsable, reincidencia.
- El valor diario de la UMA vigente debe confirmarse con la publicación del INEGI en el DOF. `[verificar]`
- Las sanciones son sin perjuicio de responsabilidad civil o penal (Art. 61); delitos en Arts. 62-64.

### 8. Nota del revisor

> **⚠️ Nota del revisor**
> - **Fuentes:** [LegalDataHunter ✓ / no conectado — citas de conocimiento del modelo, verificar]
> - **Expediente:** [número]
> - **Tipo de procedimiento:** [protección de derechos / verificación / sanciones / recurso de revisión]
> - **Plazo crítico:** `[review: vence AAAA-MM-DD — verificar calendario de días inhábiles de la Secretaría]`
> - **Reglamento:** [no se usó / se usó el Reglamento de 2011 en: … `[verificar]`]
> - **Defensas identificadas:** [N procedimentales / N de fondo / ninguna — solo mitigación]
> - **Marcado para tu criterio:** [N elementos marcados `[review]` en línea]
> - **Antes de presentar:** confirmar plazo con el oficio, adjuntar todas las pruebas, aprobar con [responsable según perfil o despacho externo]

### 9. Árbol de decisión

> **¿Qué sigue? Elige una opción:**
> 1. **Finalizar el escrito de respuesta** — Produciré la versión final para firma y presentación ante la Secretaría.
> 2. **Profundizar en una defensa** — Desarrollo la causa legal más sólida con más detalle.
> 3. **Explorar conciliación (Art. 49)** — Preparo una propuesta de acuerdo con el titular y su efecto sobre el procedimiento.
> 4. **Preparar la estrategia de amparo (Art. 51)** — Si la resolución puede ser desfavorable, identifico actos reclamables, plazo y tribunal especializado competente.
> 5. **Algo diferente** — dime qué necesitas.

---

*Esto no es recomendación legal ni consultoría jurídica. La inteligencia artificial no sustituye la inteligencia humana. En caso de un problema legal, consulta a tu abogado de confianza. Para servicios de automatización legaltech o uso comercial de esta tecnología, escribe a wario@soft.law*
