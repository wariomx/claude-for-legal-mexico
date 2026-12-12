---
description: >
  Diagnóstico de cumplimiento LFPDPPP 2025 / LGPDPPSO 2025 — checklist de obligaciones del
  responsable, identificación de brechas por severidad, y plan de remediación
  priorizado. Produce tabla de hallazgos con severidad 🔴/🟠/🟡/🟢.
argument-hint: "[--sector tecnologia|salud|fintech|educacion|retail|otro]"
---

# /gap-analysis

## Cuándo se ejecuta

El usuario quiere un diagnóstico estructurado de cumplimiento de la LFPDPPP 2025 (sector privado) o la LGPDPPSO 2025 (sector público), con un mapa de brechas por severidad y un plan de remediación priorizado. Los artículos de las tablas son de la LFPDPPP 2025 (DOF 20-03-2025) `[settled — last confirmed 2026-12-12]`; para sector público, mapear cada obligación a su equivalente en la LGPDPPSO `[verificar]`.

## Instrucciones

### 1. Leer el perfil de práctica

Leer `~/.claude/plugins/config/claude-for-legal/privacidad-legal-mexico/CLAUDE.md`. Extraer:
- Tipo de responsable (sector privado / público) — determina la ley aplicable
- Tipos de datos personales tratados (especialmente si hay sensibles o de menores)
- Módulos activos — revisar solo los módulos configurados
- Sector o industria (si se proporcionó `--sector`, usar ese; si no, leer del perfil de práctica)

Si el perfil no existe o contiene `[PLACEHOLDER]`, detenerse: "Ejecuta `/privacidad-legal-mexico:cold-start-interview` primero."

### 2. Determinar el alcance

Si `--sector` no fue especificado y el perfil no lo indica, preguntar:
> ¿En qué sector opera la organización? Esto calibra las obligaciones sectoriales adicionales que el diagnóstico debe verificar (fintech → CNBV / Ley Fintech, salud → NOM-004-SSA3 / COFEPRIS, educación → datos de menores, retail → datos de clientes a escala). O di "general" para el marco base sin capas sectoriales.

### 3. Ejecutar el checklist por dominio

Para cada dominio, calificar el nivel de cumplimiento y producir la tabla de hallazgos.

**Escala de severidad:**
- 🔴 Bloqueante: brecha que expone al responsable a sanción inmediata o a un procedimiento ante la Secretaría Anticorrupción y Buen Gobierno. Requiere remediación antes de continuar el tratamiento afectado.
- 🟠 Alto: brecha significativa que crea riesgo de infracción en una inspección o procedimiento. Remediación urgente en las próximas 4 semanas.
- 🟡 Medio: brecha que debería corregirse pero no expone a sanción inmediata. Remediación en los próximos 3 meses.
- 🟢 Bajo: oportunidad de mejora o buena práctica no obligatoria. Incorporar en la siguiente revisión del ciclo.

---

#### Dominio 1: Aviso de privacidad

| # | Obligación | Base legal | Estado | Severidad | Evidencia |
|---|---|---|---|---|---|
| 1.1 | Aviso de privacidad integral publicado y accesible | Arts. 14-16 LFPDPPP | [✓/✗/Parcial] | | |
| 1.2 | El aviso contiene identidad y domicilio del responsable | Art. 15 Fr. I | [✓/✗/Parcial] | | |
| 1.3 | El aviso identifica los datos sensibles y distingue las finalidades que requieren consentimiento | Art. 15 Frs. II-III | [✓/✗/Parcial] | | |
| 1.4 | El aviso indica mecanismos para ejercer ARCO y opciones para limitar uso o divulgación | Art. 15 Frs. IV-V | [✓/✗/Parcial] | | |
| 1.5 | El aviso contiene la cláusula de aceptación o no de transferencias | Art. 35 | [✓/✗/Parcial] | | |
| 1.6 | Para datos sensibles: consentimiento expreso y por escrito | Art. 8 LFPDPPP | [✓/✗/N/A] | | |
| 1.7 | Para datos de menores: consentimiento de quien ejerce la patria potestad o tutela | Legislación civil `[verificar]` | [✓/✗/N/A] | | |
| 1.8 | Existe mecanismo para notificar cambios al aviso | Art. 15 Fr. VI LFPDPPP | [✓/✗/Parcial] | | |
| 1.9 | El aviso está actualizado (refleja el tratamiento real actual) | | [✓/✗/Incierto] | | |

#### Dominio 2: ARCO

| # | Obligación | Base legal | Estado | Severidad | Evidencia |
|---|---|---|---|---|---|
| 2.1 | Existe ventanilla de ARCO operativa (correo, portal o dirección) | Arts. 15 Fr. V y 27 LFPDPPP | [✓/✗/Parcial] | | |
| 2.2 | Hay una persona o departamento de datos personales designado | Art. 29 LFPDPPP | [✓/✗] | | |
| 2.3 | El plazo de respuesta de 20 días hábiles (y 15 para hacer efectivo) se respeta | Art. 31 LFPDPPP | [✓/✗/Incierto] | | |
| 2.4 | Existe registro de solicitudes ARCO con fecha de recepción | | [✓/✗/Parcial] | | |
| 2.5 | Existe procedimiento de verificación de identidad del titular | Arts. 28 Fr. II y 31 LFPDPPP | [✓/✗] | | |
| 2.6 | Las negativas informan el motivo y la vía de solicitud de protección de datos ante la Secretaría | Arts. 33 y 40 LFPDPPP | [✓/✗/Incierto] | | |

#### Dominio 3: Medidas de seguridad

| # | Obligación | Base legal | Estado | Severidad | Evidencia |
|---|---|---|---|---|---|
| 3.1 | Existen medidas de seguridad administrativas documentadas | Art. 18 LFPDPPP | [✓/✗/Parcial] | | |
| 3.2 | Existen medidas de seguridad físicas (control de acceso a instalaciones) | | [✓/✗/Parcial] | | |
| 3.3 | Existen medidas de seguridad técnicas (cifrado, control de acceso digital) | | [✓/✗/Parcial] | | |
| 3.4 | Las medidas de seguridad son proporcionales a los datos tratados | | [✓/✗/Incierto] | | |
| 3.5 | Para datos sensibles: las medidas de seguridad son reforzadas | | [✓/✗/N/A] | | |
| 3.6 | Existe inventario o registro de los tratamientos de datos | | [✓/✗] | | |

#### Dominio 4: Encargados y transferencias

| # | Obligación | Base legal | Estado | Severidad | Evidencia |
|---|---|---|---|---|---|
| 4.1 | Existe contrato con cada persona encargada que trata datos por cuenta del responsable | Art. 2 Fr. XII LFPDPPP; Reglamento 2011 `[verificar]` | [✓/✗/Parcial] | | |
| 4.2 | Los contratos de encargados incluyen obligaciones de confidencialidad y seguridad | Arts. 18 y 20 LFPDPPP | [✓/✗/Parcial] | | |
| 4.3 | Las transferencias a terceros tienen base legal (aceptación del titular o excepción) | Arts. 35-36 LFPDPPP | [✓/✗/Parcial] | | |
| 4.4 | Las transferencias internacionales tienen base legal y contrato si aplica | Arts. 35-36 LFPDPPP | [✓/✗/N/A] | | |
| 4.5 | Los contratos de encargados internacionales incluyen cláusulas de protección de datos | | [✓/✗/N/A] | | |

#### Dominio 5: Vulneraciones y respuesta a incidentes

| # | Obligación | Base legal | Estado | Severidad | Evidencia |
|---|---|---|---|---|---|
| 5.1 | Existe protocolo de respuesta a incidentes de seguridad documentado | Art. 18 LFPDPPP | [✓/✗] | | |
| 5.2 | El protocolo prevé informar de forma inmediata a los titulares (sector público: sin dilación, y a la Secretaría o la Autoridad garante) | Art. 19 LFPDPPP; Art. 34 LGPDPPSO | [✓/✗/Parcial] | | |
| 5.3 | El protocolo incluye criterios para determinar afectación significativa de derechos patrimoniales o morales | Art. 19 LFPDPPP | [✓/✗/Parcial] | | |
| 5.4 | Existe registro de incidentes y vulneraciones ocurridas | Art. 33 LGPDPPSO (sector público); buena práctica en privado | [✓/✗] | | |
| 5.5 | Se ha realizado al menos un ejercicio de respuesta a incidentes (tabletop o simulacro) | | [✓/✗] | | |

#### Dominio 6: EIPD (si el módulo está activo)

| # | Obligación | Base legal | Estado | Severidad | Evidencia |
|---|---|---|---|---|---|
| 6.1 | Se realizan EIPDs para nuevos procesos con datos sensibles | Art. 68 LGPDPPSO (sector público); buena práctica en privado (Arts. 13 y 18 LFPDPPP) | [✓/✗/N/A] | | |
| 6.2 | Existe un umbral formal para activar una EIPD | | [✓/✗] | | |
| 6.3 | Las EIPDs están documentadas y archivadas | | [✓/✗/Parcial] | | |

#### Dominio 7: Gobernanza interna

| # | Obligación | Base legal | Estado | Severidad | Evidencia |
|---|---|---|---|---|---|
| 7.1 | Existe un responsable interno de protección de datos (DPO o equivalente) | Art. 29 LFPDPPP | [✓/✗/Parcial] | | |
| 7.2 | Existe capacitación en protección de datos para el personal | Art. 29 LFPDPPP ("fomentará la protección de datos al interior de la organización") | [✓/✗/Parcial] | | |
| 7.3 | Existe política interna de protección de datos documentada | | [✓/✗] | | |
| 7.4 | Los contratos laborales y de prestación de servicios incluyen cláusulas de confidencialidad de datos | Art. 20 LFPDPPP | [✓/✗/Parcial] | | |

### 4. Tabla resumen de hallazgos

Producir tabla ordenada por severidad:

| # | Hallazgo | Dominio | Severidad | Artículo | Acción recomendada | Plazo sugerido |
|---|---|---|---|---|---|---|
| | | | 🔴 | | | Inmediato |
| | | | 🟠 | | | 4 semanas |
| | | | 🟡 | | | 3 meses |
| | | | 🟢 | | | Próximo ciclo |

Las citas de la LFPDPPP 2025 en las tablas se verificaron contra el DOF del 20-03-2025 `[settled — last confirmed 2026-12-12]`; cualquier cita adicional o del Reglamento se marca `[verificar]`. Marcar con `[review]` los hallazgos cuya severidad depende de hechos que el skill no puede verificar directamente (ej., "¿se realizan realmente EIPDs?" requiere verificación interna).

### 5. Plan de remediación priorizado

Producir plan en tres horizontes:

**Inmediato (0-30 días) — hallazgos 🔴:**
- [Lista de acciones concretas con responsable sugerido]

**Corto plazo (1-3 meses) — hallazgos 🟠:**
- [Lista de acciones concretas]

**Mediano plazo (3-6 meses) — hallazgos 🟡:**
- [Lista de acciones concretas]

### 6. Nota del revisor

> **⚠️ Nota del revisor**
> - **Fuentes:** [LegalDataHunter ✓ / no conectado — citas de conocimiento del modelo, verificar]
> - **Cobertura:** [dominios evaluados / dominios no evaluados por falta de información]
> - **Hallazgos totales:** [N] — 🔴 [N] bloqueantes / 🟠 [N] altos / 🟡 [N] medios / 🟢 [N] bajos
> - **Marcado para tu criterio:** [N elementos marcados `[review]`]
> - **Antes de usar este diagnóstico:** [los 1-2 hallazgos más urgentes]

### 7. Árbol de decisión

> **¿Qué sigue? Elige una opción:**
> 1. **Profundizar en un dominio** — Ejecuto un análisis más detallado del dominio que me señales.
> 2. **Redactar un plan de acción** — Produciré un plan de remediación con responsable, plazo y recursos estimados para presentar al Director Jurídico o al Consejo.
> 3. **Revisar el aviso de privacidad** — `/privacidad-legal-mexico:aviso-privacidad` con el checklist completo.
> 4. **Ver esto como dashboard** — Construiré una vista HTML con tabla por severidad y grafica de distribución.
> 5. **Algo diferente** — dime qué necesitas.

---

*Esto no es recomendación legal ni consultoría jurídica. La inteligencia artificial no sustituye la inteligencia humana. En caso de un problema legal, consulta a tu abogado de confianza. Para servicios de automatización legaltech o uso comercial de esta tecnología, escribe a wario@soft.law*
