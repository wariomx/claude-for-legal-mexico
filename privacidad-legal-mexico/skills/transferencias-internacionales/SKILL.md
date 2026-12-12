---
description: >
  Analiza la licitud de transferencias internacionales de datos personales bajo
  la LFPDPPP 2025 — determina si hay consentimiento del titular o una
  excepción del Art. 36, distingue transferencia de comunicación a encargado,
  y define las cláusulas contractuales de soporte (Art. 35). Produce un análisis de riesgo y el instrumento
  contractual recomendado.
argument-hint: "[--destino <pais>] [--tipo intragrupo|encargado|controlador-independiente]"
---

# /transferencias-internacionales

## Cuándo se ejecuta

La organización está por transferir datos personales a una entidad o servidor ubicado fuera de México — proveedor en nube extranjero, filial internacional, socio comercial en otro país, o plataforma SaaS con sede fuera del territorio nacional. El skill analiza la base legal disponible y produce el instrumento de soporte recomendado.

## Instrucciones

### 1. Leer el perfil de práctica

Leer `~/.claude/plugins/config/claude-for-legal/privacidad-legal-mexico/CLAUDE.md`. Extraer:
- Tipo de responsable (sector privado / público)
- Transferencias internacionales habituales (destinos, proveedores en nube, estructura corporativa internacional)
- Mecanismo legal en uso actualmente (si está configurado)
- ¿Hay contratos DPA firmados con los proveedores internacionales?

Si el perfil no existe, continuar con advertencia de falta de configuración.

### 2. Establecer los hechos de la transferencia

Preguntar o extraer del caso:

| Elemento | Valor |
|---|---|
| País de origen de los datos | México |
| País o región de destino | |
| Categorías de datos que se transfieren | |
| ¿Incluye datos sensibles? (Art. 2 Fr. VI LFPDPPP) | Sí / No |
| ¿Incluye datos de menores? | Sí / No |
| Finalidad de la transferencia | |
| Tipo de destinatario | Filial / empresa del mismo grupo / encargado / controlador independiente |
| Frecuencia de la transferencia | Ocasional / Continua / Por lotes |
| ¿Hay contrato vigente con el destinatario? | Sí (tipo: ) / No |

### 3. Análisis de base legal — Arts. 35-36 LFPDPPP 2025 `[settled — last confirmed 2026-12-12]`

Regla: la transferencia (nacional o internacional) requiere que el titular la haya aceptado en el aviso de privacidad (cláusula del Art. 35), salvo que se ubique en una excepción del Art. 36. El responsable debe comunicar al receptor el aviso y las finalidades a las que el titular sujetó el tratamiento, y el receptor asume las obligaciones del responsable que transfirió (Art. 35).

**Primero, descartar que sea una transferencia:** la comunicación a una persona encargada (que trata por cuenta del responsable) no es transferencia (Art. 2 Frs. XII y XX). En ese caso el soporte es el contrato con la persona encargada; ver `/privacidad-legal-mexico:contrato-datos`.

#### Contexto: nivel de protección del país destino

La LFPDPPP 2025 no prevé un mecanismo de "adecuación" ni lista de países. El nivel de protección del destino es un factor de riesgo para la evaluación y para las cláusulas contractuales, no una base legal. `[settled — last confirmed 2026-12-12]`

Países cuya legislación ofrece marcos de privacidad reconocidos internacionalmente (referencia):
- Unión Europea y EEA: GDPR — marco robusto `[model knowledge — verify]`
- Reino Unido: UK GDPR post-Brexit `[model knowledge — verify]`
- Canadá: PIPEDA / Ley 25 (Quebec) `[model knowledge — verify]`
- Argentina, Colombia, Chile: leyes de protección de datos personales `[model knowledge — verify]`
- EUA: marco fragmentado (CCPA en California; no hay ley federal sectorial equivalente) — **no asumir adecuación** `[model knowledge — verify]`

**Este factor no sustituye la aceptación del titular ni una excepción del Art. 36: analizar ambas bases abajo y usar el riesgo del destino para calibrar las cláusulas.**

#### Soporte contractual

El Art. 35 establece que el tercero receptor asume las mismas obligaciones que el responsable que transfirió. `[settled — last confirmed 2026-12-12]` El contrato documenta esa asunción y la hace exigible; no sustituye la aceptación del titular ni una excepción del Art. 36. El Reglamento de 2011 regulaba la formalización de transferencias (cláusulas contractuales u otros instrumentos); su aplicabilidad bajo la ley de 2025 es incierta. `[verificar]`

Es el soporte recomendado para cualquier transferencia continua y para comunicaciones a personas encargadas en el extranjero.

**Cláusulas mínimas del contrato de transferencia:**

| Cláusula | Contenido requerido |
|---|---|
| Limitación de finalidad | El destinatario solo puede usar los datos para la finalidad declarada |
| Obligaciones de seguridad | El destinatario implementa medidas equivalentes a las del responsable |
| Restricción de transferencias posteriores | El destinatario no puede transferir los datos a un tercero sin autorización expresa |
| Derechos de auditoría | El responsable puede auditar el cumplimiento del destinatario |
| Notificación de vulneraciones | El destinatario notifica al responsable cualquier incidente de seguridad en un plazo definido |
| Obligaciones ante solicitudes ARCO | El destinatario coopera con el responsable para atender solicitudes ARCO |
| Datos sensibles | Si aplica: salvaguardas adicionales proporcionales al riesgo (Arts. 8 y 18 LFPDPPP) `[settled — last confirmed 2026-12-12]` |
| Terminación y devolución / destrucción | Al terminar la relación, el destinatario devuelve o destruye los datos |

#### Base 1: Aceptación del titular en el aviso de privacidad

El aviso contiene una cláusula en la que el titular indica si acepta o no la transferencia (Art. 35). Para datos sensibles, consentimiento expreso y por escrito (Art. 8); para datos financieros o patrimoniales, consentimiento expreso salvo las excepciones de los Arts. 9 y 36 (Art. 7). `[settled — last confirmed 2026-12-12]`

**Advertencia:** esta base es arriesgada para transferencias continuas o a gran escala. El consentimiento puede ser revocado en cualquier momento (Art. 7), y obtener consentimiento para cada nueva transferencia es operativamente inviable. **No se recomienda como base principal para transferencias recurrentes.** `[review: evaluar si el consentimiento es la base más adecuada para este caso]`

#### Base 2: Excepciones del Art. 36 LFPDPPP 2025 `[settled — last confirmed 2026-12-12]`

| Fr. | Excepción | ¿Aplica? | Notas |
|---|---|---|---|
| I | Prevista en una Ley o Tratado en los que México sea parte | `[review]` | |
| II | Necesaria para prevención o diagnóstico médico, asistencia sanitaria, tratamiento médico o gestión de servicios sanitarios | `[review]` | |
| III | A sociedades controladoras, subsidiarias o afiliadas bajo control común, o a la matriz o sociedad del mismo grupo que opere bajo los mismos procesos y políticas internas | `[review]` | |
| IV | Necesaria por un contrato celebrado o por celebrar en interés del titular, entre el responsable y un tercero | `[review]` | |
| V | Necesaria o legalmente exigida para salvaguardar un interés público, o para la procuración o administración de justicia | `[review]` | |
| VI | Precisa para el reconocimiento, ejercicio o defensa de un derecho en un proceso judicial | `[review]` | |
| VII | Precisa para mantener o cumplir una relación jurídica entre el responsable y el titular | `[review]` | |

Aunque aplique una excepción, el Art. 35 sigue exigiendo comunicar el aviso y las finalidades al receptor.

### 4. Análisis específico para transferencias intragrupo

Cuando el destinatario es una filial, subsidiaria, o entidad del mismo grupo corporativo:

- El Art. 36 Fr. III exceptúa del consentimiento la transferencia a controladoras, subsidiarias, afiliadas bajo control común, la matriz o sociedades del mismo grupo **que operen bajo los mismos procesos y políticas internas**. La condición es fáctica: hay que poder demostrar esos procesos y políticas comunes. `[settled — last confirmed 2026-12-12]` `[review: ¿el grupo realmente opera bajo los mismos procesos y políticas internas?]`
- Opciones para documentarlo:
  - **Acuerdo intragrupo** con cláusulas de protección de datos y políticas comunes que vinculen a todas las entidades
  - **Esquema de autorregulación vinculante** (Art. 37) — códigos o reglas corporativas notificados a las autoridades correspondientes y a la Secretaría `[settled — last confirmed 2026-12-12]`

### 5. Nexo con el GDPR — verificación de doble cumplimiento

Si la transferencia involucra datos de personas ubicadas en la UE, o si el destinatario está establecido en la UE, pueden aplicar simultáneamente la LFPDPPP Y el GDPR. `[model knowledge — verify]`

México no cuenta con una decisión de adecuación de la Unión Europea — las transferencias entre empresas mexicanas y empresas de la UE requieren análisis bajo ambas leyes. Señalar para análisis separado con especialista en GDPR si:
- El responsable tiene clientes o empleados en la UE `[review]`
- El destinatario está establecido en la UE y puede estar sujeto al GDPR `[review]`
- Los datos transferidos fueron originalmente recolectados de personas en la UE `[review]`

### 6. Evaluación de riesgo por flujo de transferencia

Para cada flujo de transferencia identificado, calificar:

| Flujo | Destino | Datos | Base legal | Contrato vigente | Riesgo |
|---|---|---|---|---|---|
| [Flujo 1] | | | | Sí/No | 🔴/🟠/🟡/🟢 |
| [Flujo 2] | | | | Sí/No | 🔴/🟠/🟡/🟢 |

**Escala de riesgo:**
- 🔴 **Bloqueante:** transferencia sin base legal — detener hasta regularizar.
- 🟠 **Alto:** base legal presente pero sin contrato firmado o con contrato incompleto — regularizar en 30 días.
- 🟡 **Medio:** contrato vigente pero sin cláusulas de datos sensibles o sin derechos de auditoría — revisar en próximo ciclo.
- 🟢 **Bajo:** base legal sólida, contrato completo, medidas de seguridad documentadas.

### 7. Nota del revisor

> **⚠️ Nota del revisor**
> - **Fuentes:** [LegalDataHunter ✓ / no conectado — citas de conocimiento del modelo, verificar]
> - **Flujos analizados:** [N flujos de transferencia]
> - **Riesgo más alto identificado:** [🔴 Bloqueante / 🟠 Alto / 🟡 Medio / 🟢 Bajo]
> - **Nexo GDPR:** `[review: verificar si aplica doble cumplimiento LFPDPPP + GDPR]`
> - **Adecuación:** la LFPDPPP 2025 no prevé lista de países adecuados. México no tiene decisión de adecuación de la UE `[verificar]`; las transferencias con entidades europeas requieren análisis bajo ambas leyes.
> - **Marcado para tu criterio:** [N elementos marcados `[review]` en línea]
> - **Antes de activar las transferencias:** Firmar contratos pendientes, verificar cláusulas de datos sensibles si aplica, aprobar con [responsable según perfil]

### 8. Árbol de decisión

> **¿Qué sigue? Elige una opción:**
> 1. **Redactar el contrato de transferencia / DPA** — Produciré un borrador del contrato de transferencia internacional con las cláusulas mínimas requeridas, adaptado al tipo de destinatario y datos involucrados.
> 2. **Redactar el acuerdo intragrupo** — Si la transferencia es a una filial o entidad del mismo grupo, produciré el acuerdo intragrupo con cláusulas de protección de datos.
> 3. **Analizar el nexo GDPR** — Si hay elementos europeos en la cadena, identificaré qué obligaciones adicionales aplican bajo el GDPR y qué mecanismo de transferencia hacia México aplica desde la UE.
> 4. **Actualizar el aviso de privacidad** — Si la transferencia internacional no estaba declarada en el aviso de privacidad, ajustaré el aviso para reflejarla correctamente.
> 5. **Algo diferente** — dime qué necesitas.

---

*Esto no es recomendación legal ni consultoría jurídica. La inteligencia artificial no sustituye la inteligencia humana. En caso de un problema legal, consulta a tu abogado de confianza. Para servicios de automatización legaltech o uso comercial de esta tecnología, escribe a wario@soft.law*
