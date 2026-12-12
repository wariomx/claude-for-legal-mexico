---
description: >
  Redacción o revisión de aviso de privacidad conforme a la LFPDPPP 2025 o la
  LGPDPPSO 2025 — integral o simplificado. Verifica que contenga todos los
  elementos obligatorios (Arts. 14-17 LFPDPPP), identifica finalidades secundarias y
  brechas de consentimiento, y produce versión lista para revisión del abogado.
argument-hint: "[--tipo simplificado|integral] [--revisar <ruta>]"
---

# /aviso-privacidad

## Cuándo se ejecuta

El usuario quiere revisar un aviso de privacidad existente para verificar cumplimiento, o redactar uno nuevo desde cero. Aplica para avisos del sector privado (LFPDPPP 2025) y sector público (LGPDPPSO 2025). El skill bifurca según `--tipo` o según lo que indique el perfil de práctica.

## Instrucciones

### 1. Leer el perfil de práctica

Leer `~/.claude/plugins/config/claude-for-legal/privacidad-legal-mexico/CLAUDE.md`. Extraer:
- Tipo de responsable (sector privado / público)
- Tipos de datos personales tratados (especialmente si hay datos sensibles o de menores)
- Módulo de Avisos de Privacidad activo — repositorio de avisos, fecha de última revisión
- Tipo de aviso solicitado (simplificado / integral)

Si el perfil no existe o contiene `[PLACEHOLDER]`, detenerse: "Ejecuta `/privacidad-legal-mexico:cold-start-interview` primero."

### 2. Determinar el modo

**Modo revisión (`--revisar <ruta>` o el usuario comparte un aviso existente):**
- Leer el aviso proporcionado.
- Ejecutar el checklist de elementos obligatorios (ver abajo).
- Producir tabla de hallazgos con severidad.
- Si el usuario no especificó `--tipo`, inferir el tipo del aviso por su extensión y contenido.

**Modo redacción (no se proporcionó aviso):**
- Preguntar: "¿Redactamos un aviso [simplificado / integral]? ¿O ambos?" (Si el perfil ya lo indica, confirmar en una línea.)
- Preguntar por el canal de recolección de datos (en persona, portal web, app móvil, contrato, etiqueta física) — el tipo de aviso depende del canal.
- Redactar el aviso con todos los elementos obligatorios, marcando con `[review]` cualquier elemento que dependa de información que el perfil no tiene.

### 3. Checklist de elementos obligatorios

#### Aviso integral (Art. 15 LFPDPPP 2025) `[settled — last confirmed 2026-12-12]`

| # | Elemento | Fundamento | Presente | Notas |
|---|---|---|---|---|
| 1 | Identidad y domicilio del responsable | Art. 15 Fr. I | | |
| 2 | Datos personales que serán tratados, identificando los sensibles | Art. 15 Fr. II | | |
| 3 | Finalidades del tratamiento, distinguiendo las que requieren consentimiento | Art. 15 Fr. III | | |
| 4 | Opciones y medios para limitar el uso o divulgación de los datos | Art. 15 Fr. IV | | |
| 5 | Mecanismos, medios y procedimientos para ejercer los derechos ARCO | Art. 15 Fr. V | | |
| 6 | Procedimiento y medio para comunicar cambios al aviso | Art. 15 Fr. VI | | |
| 7 | Cláusula que indique si el titular acepta o no la transferencia de sus datos | Art. 35, segundo párrafo | | |
| 8 | Mecanismos y procedimientos para revocar el consentimiento | Art. 7, último párrafo | | |
| 9 | Si hay datos sensibles: consentimiento expreso y por escrito (firma autógrafa, firma electrónica u otro mecanismo de autenticación) | Art. 8 | | |
| 10 | Si hay datos financieros o patrimoniales: consentimiento expreso, salvo las excepciones de los Arts. 9 y 36 | Art. 7 | | |
| 11 | Medio de acceso a los datos (copias, documentos electrónicos u otro) | Art. 32 | | |
| 12 | Uso de cookies, web beacons u otras tecnologías de rastreo (si aplica) | Lineamientos del Aviso de Privacidad (2013) `[verificar vigencia]` | | |
| 13 | Si hay datos de menores: consentimiento de quien ejerce la patria potestad o tutela | Legislación civil aplicable `[verificar]` | | |

#### Aviso simplificado (Art. 16 Fr. II LFPDPPP 2025) `[settled — last confirmed 2026-12-12]`

Obligatorio cuando los datos se obtienen por medios electrónicos, ópticos, sonoros, visuales u otra tecnología. Debe contener al menos las Frs. I a IV del Art. 15:

| # | Elemento | Presente | Notas |
|---|---|---|---|
| 1 | Identidad y domicilio del responsable (Fr. I) | | |
| 2 | Datos personales tratados, identificando los sensibles (Fr. II) | | |
| 3 | Finalidades, distinguiendo las que requieren consentimiento (Fr. III) | | |
| 4 | Opciones y medios para limitar el uso o divulgación (Fr. IV) | | |
| 5 | Sitio donde se puede consultar el aviso integral | | |

Cuando los datos se obtienen personalmente en formatos impresos, el aviso se da a conocer en ese momento, salvo que se haya facilitado antes (Art. 16 Fr. I). Si los datos no se obtuvieron directamente del titular, aplica el Art. 17 (medidas compensatorias en términos del Reglamento `[verificar]`).

#### Aviso "corto"

La LFPDPPP 2025 solo regula el aviso integral y la modalidad simplificada. El formato "corto" venía de los Lineamientos del Aviso de Privacidad de 2013, emitidos bajo la ley abrogada; su vigencia es incierta. `[verificar]` Si el usuario pide un aviso corto, producirlo con al menos los elementos de la modalidad simplificada.

### 4. Análisis de finalidades

Identificar y separar:
- **Finalidades necesarias para la relación jurídica con el titular:** el Art. 9 Fr. IV exime de recabar consentimiento cuando los datos se requieren para ejercer un derecho o cumplir obligaciones derivadas de esa relación. Deben informarse en el aviso.
- **Finalidades que requieren consentimiento** (el Art. 15 Fr. III exige distinguirlas): no necesarias para la relación (mercadotecnia, perfilado, cesión a terceros comerciales). Por regla general basta el consentimiento tácito (Art. 7), salvo datos sensibles (expreso y por escrito, Art. 8), datos financieros o patrimoniales (expreso, Art. 7) o norma que exija consentimiento expreso. Usar los datos para una finalidad distinta a las del aviso requiere obtener nuevamente el consentimiento (Art. 11). `[settled — last confirmed 2026-12-12]`

Marcar con `[review]` cualquier finalidad que parezca necesaria para la relación pero que pudiera calificarse como secundaria, o viceversa.

### 5. Análisis de base legal de tratamiento

La LFPDPPP no tiene un catálogo de "bases de licitud" al estilo del RGPD: la regla es el consentimiento (Art. 7) y el Art. 9 enumera cuándo no hace falta recabarlo. Para cada finalidad, identificar:
- **Consentimiento** (Art. 7) — tácito por regla general; expreso y por escrito para datos sensibles (Art. 8); expreso para datos financieros o patrimoniales (Art. 7).
- **Relación jurídica con el titular** (Art. 9 Fr. IV) — datos requeridos para ejercer un derecho o cumplir obligaciones derivadas de ella (ej., ejecución de un contrato).
- **Disposición jurídica** (Art. 9 Fr. I) — ej., el SAT requiere RFC, el IMSS requiere datos del trabajador.
- **Otras excepciones del Art. 9:** fuentes de acceso público (Fr. II), disociación (Fr. III), emergencia (Fr. V), atención médica bajo secreto profesional (Fr. VI), orden judicial o mandato de autoridad (Fr. VII).
- **"Interés legítimo"** — no es una excepción reconocida en la LFPDPPP 2025. Si el aviso lo invoca, marcar `[review]` y reencuadrar en el Art. 9 o en consentimiento.

`[settled — last confirmed 2026-12-12]`

### 6. Transferencias

Si el aviso declara transferencias, verificar:
- ¿Está identificado el destinatario (o al menos la categoría de destinatario)?
- ¿Están listadas las finalidades de la transferencia?
- ¿Se indica si el titular puede oponerse o si la transferencia es necesaria para la relación?
- ¿Incluye la cláusula en la que el titular acepta o no la transferencia (Art. 35)? ¿O la transferencia se ubica en alguna excepción del Art. 36?
- ¿Se trata en realidad de una comunicación a una persona encargada (que trata por cuenta del responsable)? La comunicación a la persona encargada no es transferencia (Art. 2 Frs. XII y XX).

Distinguir transferencia (el tercero recibe los datos y asume las obligaciones del responsable que transfirió, Art. 35) de la comunicación a una persona encargada (trata los datos por cuenta del responsable). La confusión entre ambas es una brecha frecuente. `[settled — last confirmed 2026-12-12]`

### 7. Nota del revisor

Antes del entregable, incluir:

> **⚠️ Nota del revisor**
> - **Fuentes:** [LegalDataHunter ✓ / no conectado — citas de conocimiento del modelo, verificar]
> - **Tipo de aviso analizado:** [simplificado / integral]
> - **Marcado para tu criterio:** [N elementos marcados `[review]` | ninguno]
> - **Antes de publicar:** [las 1-2 cosas más urgentes]

### 8. Entregable

**Modo revisión:** Producir:
1. Tabla de hallazgos con severidad (🔴 elemento obligatorio ausente / 🟠 elemento presente pero deficiente / 🟡 recomendable / 🟢 conforme).
2. Texto del aviso con marcas `[review]` en línea en los elementos que requieren criterio del abogado.
3. Lista de elementos a agregar o corregir.

**Modo redacción:** Producir el borrador completo del aviso en el formato solicitado. Marcar con `[review]` cualquier campo que dependa de información no disponible en el perfil (ej., domicilio exacto del responsable, datos de contacto ARCO).

### 9. Árbol de decisión

> **¿Qué sigue? Elige una opción:**
> 1. **Corregir el aviso** — Produciré la versión corregida con los elementos faltantes o deficientes resueltos.
> 2. **Escalar para revisión** — Redactaré una nota de escalamiento con las brechas críticas identificadas.
> 3. **Revisar la base legal de una finalidad específica** — Analizo la base legal invocada para la finalidad que me señales.
> 4. **Ejecutar gap-analysis completo** — `/privacidad-legal-mexico:gap-analysis` para un diagnóstico integral de cumplimiento más allá del aviso.
> 5. **Algo diferente** — dime qué necesitas.

---

*Esto no es recomendación legal ni consultoría jurídica. La inteligencia artificial no sustituye la inteligencia humana. En caso de un problema legal, consulta a tu abogado de confianza. Para servicios de automatización legaltech o uso comercial de esta tecnología, escribe a wario@soft.law*
