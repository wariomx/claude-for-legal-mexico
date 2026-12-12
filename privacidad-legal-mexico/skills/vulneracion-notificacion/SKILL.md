---
description: >
  Protocolo de respuesta a vulneración de seguridad de datos personales —
  determina si la vulneración afecta de forma significativa derechos
  patrimoniales o morales de los titulares, lo que obliga a informarles de
  forma inmediata (Art. 19 LFPDPPP); en sector público, informar sin dilación
  al titular y, según corresponda, a la Secretaría o la Autoridad garante
  (Art. 34 LGPDPPSO). Borrador de aviso a titulares y checklist de contención.
argument-hint: "[--fecha-descubrimiento <AAAA-MM-DD>]"
---

# /vulneracion-notificacion

## Marco vigente — leer antes de todo

- **Sector privado (LFPDPPP 2025, Art. 19):** las vulneraciones de seguridad ocurridas en cualquier fase del tratamiento que **afecten de forma significativa los derechos patrimoniales o morales** de los titulares les serán informadas **de forma inmediata** por el responsable, para que puedan tomar medidas en defensa de sus derechos. `[settled — last confirmed 2026-12-12]`
- **La LFPDPPP no establece un plazo en horas ni una obligación de notificar a la autoridad.** El "plazo de 72 horas" proviene del RGPD europeo, no del derecho mexicano. No usarlo como regla legal. Si el perfil o el contrato del responsable fija un plazo interno (por ejemplo, 72 horas), tratarlo como política interna o contractual, no como obligación legal.
- **Sector público (LGPDPPSO 2025, Arts. 33-35):** el responsable lleva una bitácora de vulneraciones (Art. 33); informa **sin dilación alguna** al titular y, según corresponda, a la Secretaría Anticorrupción y Buen Gobierno o a la Autoridad garante, las vulneraciones que afecten de forma significativa derechos patrimoniales o morales, en cuanto se confirme que ocurrió y se hayan iniciado acciones de revisión (Art. 34); y el aviso al titular contiene al menos los elementos del Art. 35. `[settled — last confirmed 2026-12-12]`
- **Reglamento de la LFPDPPP (DOF 21-12-2011):** contenía reglas sobre fases del aviso a titulares y medidas de seguridad. No fue abrogado expresamente, pero su aplicabilidad bajo la ley de 2025 es incierta. Cualquier regla tomada de él va marcada `[verificar]`.
- **Obligaciones sectoriales:** pueden existir deberes adicionales de aviso a reguladores sectoriales (por ejemplo, CNBV para entidades financieras). `[verificar regulación sectorial aplicable]`

## Cuándo se ejecuta

La organización detectó o sospecha un incidente de seguridad que pudo comprometer datos personales. El skill ayuda a: (a) determinar si es una vulneración que afecta de forma significativa derechos de los titulares; (b) fijar la cronología de "informar de forma inmediata" o "sin dilación"; (c) redactar el aviso a titulares y, en sector público, a la autoridad; y (d) documentar la decisión.

## Instrucciones

### 1. Leer el perfil de práctica

Leer `~/.claude/plugins/config/claude-for-legal/privacidad-legal-mexico/CLAUDE.md`. Extraer:
- Tipo de responsable (sector privado / público) — define la ley aplicable
- Responsable de activar el protocolo (CISO / Director Jurídico / área de privacidad)
- Criterio interno de "vulneración significativa" y cualquier plazo interno o contractual de aviso
- Tipos de datos personales tratados (especialmente datos sensibles y financieros)
- Módulo de Vulneraciones activo

Si el módulo no está activo o el perfil no existe, detenerse y pedir cold-start-interview.

### 2. Intake del incidente

| Campo | Valor |
|---|---|
| **Fecha y hora de descubrimiento** | [CAMPO CRÍTICO — ancla de la cronología de aviso] |
| Fecha y hora en que se confirmó la vulneración | |
| Descripción del incidente | |
| Sistemas o bases de datos afectados | |
| Tipos de datos personales comprometidos | |
| Número estimado de titulares afectados | |
| ¿El incidente sigue activo? | Sí / No / Incierto |
| Medidas de contención adoptadas | |
| ¿Se ha determinado la causa raíz? | |
| ¿Hay encargados involucrados? | |

**REGLA DURA — "de forma inmediata" no es "cuando terminemos de investigar".** La ley no da un plazo en horas, pero "inmediata" (LFPDPPP) y "sin dilación alguna" (LGPDPPSO) se leen contra el responsable. Documentar con fecha y hora cada paso: descubrimiento, confirmación, decisión de informar y envío del aviso. Cuando haya duda sobre si el aviso fue oportuno, marcar `[review: oportunidad del aviso — "de forma inmediata"]`.

### 3. ¿Es una vulneración y afecta de forma significativa?

La LFPDPPP 2025 no define "vulneración de seguridad"; su Art. 18 obliga a proteger los datos contra daño, pérdida, alteración, destrucción o uso, acceso o tratamiento no autorizado. Usar esos supuestos como criterio de análisis. `[settled — last confirmed 2026-12-12]`

| Criterio | Sí / No / Incierto | Notas |
|---|---|---|
| ¿Hubo pérdida o destrucción no autorizada de datos personales? | | |
| ¿Hubo robo, extravío o copia no autorizada? | | |
| ¿Hubo uso, acceso o tratamiento no autorizado? | | |
| ¿Hubo daño, alteración o modificación no autorizada? | | |
| ¿Los datos identifican o hacen identificables a personas físicas? | | |

Si algún criterio es "Sí" o "Incierto", evaluar la afectación significativa:

| Factor | Presente | Severidad |
|---|---|---|
| Datos sensibles comprometidos (Art. 2 Fr. VI LFPDPPP) | | 🔴 |
| Datos financieros o patrimoniales (cuenta, tarjeta) | | 🔴 |
| Datos de menores | | 🔴 |
| Datos útiles para robo de identidad | | 🔴 |
| Datos ya usados de forma maliciosa | | 🔴 |
| Más de [umbral del perfil] titulares afectados | | 🟠 |
| Datos de identificación básica (nombre, correo) sin contexto sensible | | 🟡 |

La determinación de "afectación significativa" es un juicio jurídico: marcar con `[review]`. Si es incierta, el error recuperable es informar.

### 4. Checklist de contención

- [ ] Aislar los sistemas afectados
- [ ] Preservar evidencia (logs, capturas, registros de acceso)
- [ ] Cambiar credenciales comprometidas o potencialmente comprometidas
- [ ] Activar al responsable interno del protocolo
- [ ] Documentar cada acción con fecha y hora
- [ ] Revisar obligaciones contractuales de aviso a clientes o encargados
- [ ] Revisar obligaciones sectoriales adicionales `[verificar regulación sectorial aplicable]`
- [ ] Sector público: registrar la vulneración en la bitácora (Art. 33 LGPDPPSO)

**Consecuencias:** vulnerar la seguridad de bases de datos cuando resulte imputable al responsable es infracción (Art. 58 Fr. XI LFPDPPP), sancionable con multa de 200 a 320,000 veces la UMA, que puede duplicarse con datos sensibles (Art. 59 Fr. III y último párrafo). `[settled — last confirmed 2026-12-12]`

### 5. Nota del revisor

> **⚠️ Nota del revisor**
> - **Fuentes:** [LegalDataHunter ✓ / no conectado — citas de conocimiento del modelo, verificar]
> - **Ley aplicable:** [LFPDPPP Art. 19 / LGPDPPSO Arts. 33-35]
> - **Cronología:** descubrimiento [fecha/hora] · confirmación [fecha/hora] · aviso [fecha/hora] `[review: oportunidad del aviso]`
> - **Afectación significativa:** `[review: determinación]`
> - **Marcado para tu criterio:** [N elementos marcados `[review]` | ninguno]
> - **Antes de enviar:** confirmar hechos, revisar contención, aprobar con [responsable según perfil]

### 6. Borrador de aviso a titulares

En lenguaje llano. Para sector público, el Art. 35 LGPDPPSO exige al menos los cinco primeros elementos; para sector privado son buena práctica alineada al propósito del Art. 19 (que el titular pueda defender sus derechos):

1. La naturaleza del incidente
2. Los datos personales comprometidos
3. Recomendaciones sobre las medidas que el titular puede adoptar para proteger sus intereses
4. Las acciones correctivas realizadas de forma inmediata
5. Los medios donde puede obtener más información
6. Datos de contacto de la persona o departamento de datos personales (Art. 29 LFPDPPP)

Marcar con `[review]` cualquier campo que dependa de información no disponible.

### 7. Aviso a la autoridad (solo sector público, o si una norma sectorial lo exige)

Sector público: informar a la Secretaría o a la Autoridad garante "según corresponda" (Art. 34 LGPDPPSO). Contenido sugerido: datos del responsable, descripción del incidente, datos y titulares afectados, consecuencias posibles, medidas adoptadas, aviso a titulares y contacto. El formato oficial, si existe, debe confirmarse. `[verificar]`

Sector privado: la LFPDPPP no obliga a notificar a la Secretaría. Valorar con el abogado si un aviso voluntario conviene. `[review]`

### 8. Árbol de decisión

> **¿Qué sigue? Elige una opción:**
> 1. **Finalizar el aviso a titulares** — Produciré la versión final para envío inmediato.
> 2. **Aviso a la autoridad** — Sector público, o si hay una norma sectorial que lo exige: redactaré el aviso.
> 3. **Escalar internamente** — Nota de escalamiento al [responsable según el perfil] con hechos clave y decisiones pendientes.
> 4. **Obligaciones sectoriales y contractuales** — Análisis de avisos a reguladores sectoriales, clientes o encargados.
> 5. **Algo diferente** — dime qué necesitas.

---

*Esto no es recomendación legal ni consultoría jurídica. La inteligencia artificial no sustituye la inteligencia humana. En caso de un problema legal, consulta a tu abogado de confianza. Para servicios de automatización legaltech o uso comercial de esta tecnología, escribe a wario@soft.law*
