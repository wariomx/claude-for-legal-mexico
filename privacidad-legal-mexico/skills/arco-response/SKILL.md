---
description: >
  Gestión de solicitud de derechos ARCO (Acceso, Rectificación, Cancelación,
  Oposición) — recepción, clasificación, verificación de identidad, cómputo de
  plazo de respuesta (20 días hábiles desde la recepción, Art. 31
  LFPDPPP 2025), y borrador de respuesta. Marca con [review: plazo ARCO] la fecha límite calculada.
argument-hint: "[--tipo acceso|rectificacion|cancelacion|oposicion]"
---

# /arco-response

## Cuándo se ejecuta

El usuario ha recibido una solicitud de derechos ARCO y necesita: (a) registrarla, calcular el plazo y redactar la respuesta; o (b) revisar una solicitud ya recibida para determinar si procede.

## Instrucciones

### 1. Leer el perfil de práctica

Leer `~/.claude/plugins/config/claude-for-legal/privacidad-legal-mexico/CLAUDE.md`. Extraer:
- Ventanilla ARCO (correo, formulario, dirección física)
- Responsable de atención
- Mecanismo de verificación de identidad
- Tabla de plazos activos

Si el módulo ARCO no está activado o el perfil no existe, detenerse: "Ejecuta `/privacidad-legal-mexico:cold-start-interview` primero."

### 2. Intake de la solicitud

Preguntar (o extraer del documento compartido por el usuario):

| Campo | Valor |
|---|---|
| Folio interno | [asignar si no existe] |
| Tipo de derecho | Acceso / Rectificación / Cancelación / Oposición |
| Nombre del titular | |
| Canal de recepción | correo / formulario / físico / otro |
| **Fecha y hora de recepción** | [CAMPO CRÍTICO — ver regla dura abajo] |
| ¿Se verificó identidad del titular? | Sí / No / Parcial |
| Datos solicitados / objeto de la solicitud | |
| ¿Solicitud completa? | Sí / No — ¿qué falta? |

**REGLA DURA — Fecha de recepción:**
El plazo de 20 días hábiles corre desde la **fecha de recepción de la solicitud**, no desde que fue leída, asignada o procesada. Si la solicitud llegó por correo electrónico el lunes a las 11 PM, el plazo corre desde ese momento, no desde el martes. Si llegó por cualquier canal, se registra con fecha y hora de llegada. Un sistema de acuse de recibo automático (respuesta automática de correo con fecha y hora) es la única defensa confiable contra disputas de plazos. El plazo corre "desde la fecha en que se recibió la solicitud" (Art. 31 LFPDPPP). `[settled — last confirmed 2026-12-12]`

### 3. Clasificación del tipo de derecho

Para cada tipo de derecho, el análisis previo a la respuesta es diferente:

**Acceso (Art. 22 LFPDPPP):** El titular tiene derecho a acceder a sus datos personales en posesión del responsable y a conocer la información relacionada con las condiciones y generalidades del tratamiento. La obligación se cumple poniendo los datos a disposición del titular o expidiendo copias simples, documentos electrónicos u otro medio que determine el responsable en el aviso de privacidad (Art. 32). La entrega procede previa acreditación de la identidad del titular o representante (Art. 31). `[settled — last confirmed 2026-12-12]`

**Rectificación (Arts. 23 y 30 LFPDPPP):** El titular tiene derecho a solicitar la rectificación de sus datos cuando sean inexactos, incompletos o no estén actualizados. En la solicitud debe indicar las modificaciones y aportar la documentación que las sustente (Art. 30). `[settled — last confirmed 2026-12-12]` Si los datos fueron transferidos, valorar avisar a los terceros receptores. `[verificar — la regla de comunicar la rectificación a terceros venía del régimen anterior]`

**Cancelación (Arts. 24-25 LFPDPPP):** El titular puede solicitar en todo momento la cancelación de sus datos. La cancelación da lugar a un periodo de bloqueo (Art. 2 Fr. III) antes de la supresión. El Art. 25 enumera los casos en que el responsable no está obligado a cancelar. `[settled — last confirmed 2026-12-12]` El plazo de bloqueo aplicable debe confirmarse. `[verificar]`

**Oposición (Art. 26 LFPDPPP):** El titular puede oponerse al tratamiento o exigir que cese (I) por causa legítima cuando su situación específica lo requiera para evitar un daño o perjuicio, o (II) cuando sus datos se sometan a un tratamiento automatizado sin intervención humana que le produzca efectos jurídicos no deseados o afecte significativamente sus intereses, derechos o libertades. No procede cuando el tratamiento es necesario para cumplir una obligación legal del responsable. `[settled — last confirmed 2026-12-12]` También es la vía para oponerse a finalidades que no son necesarias para la relación (ej., mercadotecnia).

### 4. Verificación de identidad del titular

El responsable puede requerir documentos que acrediten la identidad del titular antes de proceder. Verificar conforme al mecanismo registrado en el perfil de práctica:

- ¿Se presentó identificación oficial vigente (o su equivalente digital)?
- Si actúa un representante: ¿hay poder notarial o instrumento de mandato?
- ¿Los datos de contacto del titular coinciden con los registros del responsable?

Requisitos de la solicitud: Art. 28 LFPDPPP (nombre y medio para notificaciones, documentos de identidad o representación, descripción de los datos, derecho que se ejerce, elementos de localización). `[settled — last confirmed 2026-12-12]` Si la solicitud es incompleta, la LFPDPPP 2025 no fija el plazo de prevención al titular; el Reglamento de 2011 lo regulaba y su aplicabilidad bajo la ley de 2025 es incierta. `[verificar]`

### 5. Cómputo del plazo

**Plazo de respuesta:** máximo 20 días desde la fecha en que se recibió la solicitud, para comunicar la determinación adoptada (Art. 31 LFPDPPP). `[settled — last confirmed 2026-12-12]`

**Efectividad:** si la solicitud es procedente, el responsable debe hacerla efectiva dentro de los 15 días siguientes a la fecha en que comunica la respuesta (Art. 31). Es una obligación del responsable, no un plazo del titular. `[settled — last confirmed 2026-12-12]`

**Ampliación:** ambos plazos pueden ampliarse **una sola vez por un periodo igual**, siempre que lo justifiquen las circunstancias del caso (Art. 31). Documentar la justificación y comunicarla al titular antes del vencimiento. `[settled — last confirmed 2026-12-12]`

**Cómputo:** la LFPDPPP define "días" como días hábiles (Art. 2 Fr. VIII). Excluir sábados, domingos y días inhábiles oficiales; el calendario de referencia (oficial federal, de la Secretaría Anticorrupción y Buen Gobierno o el que fije el Reglamento) debe confirmarse. `[verificar]`

Marcar la fecha límite calculada con: `[review: plazo ARCO vence AAAA-MM-DD — verificar días inhábiles aplicables]`

### 6. Análisis de procedencia

Determinar si la solicitud es:

**Procedente:** el titular tiene derecho al ejercicio solicitado y no aplica ninguna excepción legal.

**Improcedente (con causa legal):** causas generales de negativa (Art. 33 LFPDPPP):
- I. El titular o su representante no están debidamente acreditados
- II. Los datos no están en posesión del responsable
- III. Se lesionan derechos de un tercero
- IV. Existe impedimento legal o resolución de autoridad competente que restringe el acceso, la rectificación, la cancelación o la oposición
- V. La rectificación, cancelación u oposición ya se realizó

La negativa puede ser parcial y debe informar el motivo por el mismo medio de la solicitud, con las pruebas pertinentes (Art. 33).

Para **cancelación**, además, los supuestos del Art. 25 (Frs. I-VII: datos de un contrato necesarios para su cumplimiento, tratamiento por disposición legal, actuaciones judiciales o administrativas fiscales o penales, interés jurídico del titular, interés público, obligación del titular, atención médica bajo secreto profesional). Para **oposición**, el último párrafo del Art. 26. `[settled — last confirmed 2026-12-12]`

Marcar la causa de improcedencia con `[review]` — la determinación de si una excepción aplica es un juicio jurídico.

**Información adicional requerida:** si la solicitud no contiene suficiente información para identificar los datos o el alcance, informar al titular qué documentos o información debe aportar.

### 7. Nota del revisor

> **⚠️ Nota del revisor**
> - **Fuentes:** [LegalDataHunter ✓ / no conectado — citas de conocimiento del modelo, verificar]
> - **Folio:** [número de folio]
> - **Plazo vence:** `[review: AAAA-MM-DD — verificar días inhábiles]`
> - **Marcado para tu criterio:** [N elementos marcados `[review]` | ninguno]
> - **Antes de enviar la respuesta:** [las 1-2 cosas más urgentes]

### 8. Borrador de respuesta

Producir el borrador de respuesta al titular en español llano. La respuesta debe:
- Confirmar la recepción y el folio asignado
- Indicar el tipo de derecho ejercido
- Indicar si es procedente, improcedente o si se requiere información adicional
- Si es procedente: informar cómo y cuándo se cumplirá el derecho
- Si es improcedente: expresar la causa legal aplicable (Art. 33) y el medio de impugnación disponible: solicitud de protección de datos ante la Secretaría Anticorrupción y Buen Gobierno dentro de los 15 días siguientes a la comunicación de la respuesta (Art. 40 LFPDPPP)
- Si hay ampliación: expresar la causa que la justifica y la nueva fecha límite (Art. 31)

Marcar con `[review]` cualquier determinación que requiera criterio del abogado (ej., si una excepción legal aplica al caso concreto, si los datos son o no "necesarios" para la relación).

### 9. Actualizar el perfil de práctica

Actualizar la tabla de plazos activos en `~/.claude/plugins/config/claude-for-legal/privacidad-legal-mexico/CLAUDE.md` con la nueva solicitud registrada.

### 10. Árbol de decisión

> **¿Qué sigue? Elige una opción:**
> 1. **Enviar la respuesta** — Revisaré el borrador una vez más y te daré la versión final para firma.
> 2. **Escalar** — Redactaré una nota de escalamiento al [responsable según el perfil] con los hechos clave y qué decisión se necesita (especialmente si la solicitud toca datos sensibles o hay una excepción legal dudosa).
> 3. **Requerir información adicional al titular** — Redactaré el escrito de requerimiento de información adicional.
> 4. **Revisar excepciones legales** — Analizo más a fondo si la excepción invocada aplica a los hechos concretos.
> 5. **Algo diferente** — dime qué necesitas.

---

*Esto no es recomendación legal ni consultoría jurídica. La inteligencia artificial no sustituye la inteligencia humana. En caso de un problema legal, consulta a tu abogado de confianza. Para servicios de automatización legaltech o uso comercial de esta tecnología, escribe a wario@soft.law*
