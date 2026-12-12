---
description: >
  Triaja un asunto o situación de competencia económica contra el marco de la
  Ley Federal de Competencia Económica (LFCE, reformada DOF 16-07-2025) y la
  práctica de la Comisión Nacional Antimonopolio (CNA), que sustituyó a la
  COFECE. Clasifica el riesgo de prácticas monopólicas absolutas o relativas,
  evalúa si una concentración supera los umbrales de autorización previa, y
  determina si la situación requiere un programa de cumplimiento, asesoría
  especializada o notificación proactiva. Produce un memorándum de triaje con
  hallazgos, nivel de riesgo y árbol de decisión.
argument-hint: "[descripción del asunto o pega el texto del contrato / operación]"
---

# Skill: competencia-triage (regulatorio-legal-mexico)

## Propósito

La autoridad de competencia económica en México es la **Comisión Nacional Antimonopolio (CNA)**, organismo público descentralizado sectorizado a la Secretaría de Economía. Sustituyó a la COFECE (extinta) conforme a la reforma a la LFCE publicada en el DOF el 16-07-2025; asumió funciones al integrarse su Pleno —la COFECE continuó hasta entonces (transitorio Segundo del decreto DOF 16-07-2025)—; la fecha de 17-10-2025 proviene de fuentes secundarias `[verificar]`, y también absorbió las facultades de competencia que tenía el IFT en telecomunicaciones y radiodifusión. Los expedientes iniciados ante la COFECE continúan ante la CNA conforme a los transitorios de la reforma `[verificar transitorio aplicable al expediente concreto]`.

La CNA investiga de oficio y puede imponer multas de hasta el **15 %** de los ingresos del agente económico por prácticas monopólicas absolutas y hasta el **10 %** por prácticas monopólicas relativas o concentraciones ilícitas (Art. 127, fracs. IV, V y VII LFCE). Realizar una concentración que exceda los umbrales del Art. 86 sin autorización previa se sanciona con multa de 50,000 veces la UMA y hasta el **8 %** de los ingresos, que sube a 200,000 UMA y hasta el **15 %** si la CNA ya había objetado la operación (Art. 127, frac. VIII LFCE). Este skill identifica si una situación genera exposición bajo la LFCE antes de que el problema sea urgente.

**Si el usuario menciona a la COFECE como autoridad vigente,** corregir la premisa: "La COFECE se extinguió; hoy la autoridad es la Comisión Nacional Antimonopolio. Las resoluciones y criterios de la COFECE siguen siendo antecedentes útiles, pero las cifras de la LFCE cambiaron en 2025."

## Flujo

### Paso 0: leer configuración

Leer el perfil de práctica en la ruta activa. Extraer:
- Sectores de exposición del módulo de Competencia Económica (CNA)
- Umbral de notificación de concentraciones configurado
- Política de cumplimiento de competencia

Si el módulo de competencia no está activo: "El módulo de Competencia Económica (CNA) no está configurado. Puedo ejecutar el triaje con parámetros genéricos, pero para resultados calibrados ejecuta `/regulatorio-legal-mexico:cold-start-interview --module cna`."

### Paso 1: obtener información del asunto

Si el usuario proporcionó texto (contrato, descripción de operación, acuerdo comercial): leerlo.

Si no hay texto: hacer preguntas de triaje:

1. "¿Qué tipo de situación quieres analizar? (concentración/M&A / acuerdo comercial / práctica de distribución / licitación / otro)"
2. "¿Quiénes son las partes? (describir brevemente — sector, tamaño aproximado, relación entre ellas: competidores / proveedor-cliente / sin relación)"
3. "¿Cuál es el objeto del acuerdo o la operación? (en una o dos oraciones)"
4. "¿Tienen las partes actividad en México?"

### Paso 2: verificar umbrales de autorización de concentraciones

Si el asunto es una concentración (M&A, fusión, adquisición, asociación en participación con control compartido):

Umbrales del Art. 86 LFCE (texto reformado DOF 16-07-2025), expresados en veces el valor diario de la UMA vigente:
- **Fracción I — valor de la operación:** el acto o sucesión de actos importa en territorio nacional, directa o indirectamente, más de **16 millones** de veces la UMA.
- **Fracción II — acumulación del 30 %:** la operación implica acumular el 30 % o más de los activos o acciones de un agente económico cuyas ventas anuales originadas en territorio nacional o activos en territorio nacional importen más de **16 millones** de veces la UMA.
- **Fracción III — umbral conjunto:** la operación implica una acumulación en territorio nacional de activos o capital social superior a **7.4 millones** de veces la UMA **y** participan dos o más agentes económicos cuyas ventas anuales originadas en territorio nacional o activos en territorio nacional, conjunta o separadamente, importen más de **40 millones** de veces la UMA.

Las cifras de la ley son fijas en UMA; lo que cambia cada año es el **valor de la UMA** (lo publica el INEGI en el DOF). **Ejecutar búsqueda web para obtener el valor diario de la UMA vigente** y convertir a pesos antes de concluir `[verificar valor UMA vigente]`.

La autorización debe obtenerse antes de los supuestos del Art. 87 LFCE (perfeccionamiento del acto o cumplimiento de la condición suspensiva, adquisición o ejercicio del control, firma del convenio de fusión, o el último acto de una sucesión). Los actos realizados sin autorización no producen efectos jurídicos (Art. 86, último párrafo).

Plazos del procedimiento de notificación (Art. 90 LFCE): prevención dentro de 10 días; solicitud de información adicional dentro de 15 días; **la CNA resuelve en 30 días** desde la recepción de la notificación o de la documentación adicional; si no resuelve en plazo, se entiende que no tiene objeción (Art. 90, frac. V). En casos excepcionalmente complejos puede ampliar ese plazo hasta por 20 días adicionales, salvo que el Ejecutivo Federal haya comunicado una cuestión de interés nacional con pronunciamiento conforme al Art. 110 Bis (Art. 90, frac. VI). Todos los plazos de la LFCE en días se entienden como **hábiles** (Art. 114 LFCE). Contenido mínimo de la notificación: Art. 89 LFCE. Existe un procedimiento simplificado cuando es notorio que la concentración no afecta la competencia (Art. 92 LFCE).

Si aplican los umbrales: "Esta operación podría requerir autorización previa de la Comisión Nacional Antimonopolio. El análisis exacto requiere los datos financieros de las partes. `[review]`"

### Paso 3: analizar riesgo de prácticas monopólicas

**Prácticas monopólicas absolutas (Art. 53 LFCE):**
¿El acuerdo o conducta involucra:
- Fijación de precios entre competidores
- División de mercados entre competidores
- Boicots colectivos
- Manipulación de licitaciones (colusión en licitaciones)

Son ilegales per se — no se evalúa su eficiencia económica. Si cualquiera aplica: clasificar 🔴 Crítico.

**Prácticas monopólicas relativas (Art. 56 LFCE):**
¿La empresa tiene poder sustancial de mercado? ¿El acuerdo o conducta involucra:
- Precios predatorios
- Ataduras (tying)
- Exclusividades
- Discriminación de precios
- Negativa de trato

Si hay indicios de poder sustancial + conducta potencialmente anticompetitiva: clasificar 🟠 Alto.

**Concentraciones con efectos anticompetitivos (Arts. 86-96 LFCE):**
¿La operación podría generar poder de mercado, reducir competencia sustancialmente, o crear una posición dominante en un mercado relevante?

**Sector telecomunicaciones y radiodifusión:** desde la reforma de 2025 la CNA conoce también de competencia en estos sectores (antes facultad del IFT, extinto). La regulación sectorial (concesiones, espectro) corresponde a la Comisión Reguladora de Telecomunicaciones (CRT), órgano de la Agencia de Transformación Digital y Telecomunicaciones. `[verificar reparto de facultades CNA–CRT para el caso concreto]`

### Paso 4: verificar estado de la práctica de cumplimiento

Si el perfil de práctica incluye información sobre el programa de cumplimiento de competencia:
- ¿Existe programa formal?
- ¿Cuándo fue la última revisión?
- ¿Se capacita al personal en riesgo de contacto con competidores?

### Paso 5: producir memorándum de triaje

```
CONFIDENCIAL — ANÁLISIS JURÍDICO INTERNO — PREPARADO BAJO LA DIRECCIÓN DE ASESOR JURÍDICO — PROTEGIDO POR SECRETO PROFESIONAL

⚠️ Nota del revisor
- Fuentes: [model knowledge — verify | web search para valor UMA vigente y criterios de la CNA]
- Leído: [descripción de lo analizado]
- Marcado para tu criterio: [N elementos [review]]
- Antes de confiar: convertir los umbrales del Art. 86 LFCE con el valor de la UMA vigente; la clasificación de poder de mercado requiere datos financieros que este triaje no tiene.

---

**Triaje de competencia económica (CNA) — [asunto / fecha]**

**Clasificación de riesgo:** [🔴 Crítico / 🟠 Alto / 🟡 Medio / 🟢 Bajo]

**Tipo de exposición identificada:**
- [ ] Concentración sujeta a autorización previa
- [ ] Práctica monopólica absoluta (ilegal per se)
- [ ] Práctica monopólica relativa (sujeta a análisis de poder de mercado)
- [ ] Sin exposición identificada con la información disponible

**Análisis:**
[Descripción de los hechos analizados, las disposiciones aplicables y el razonamiento]

**Fundamento legal:**
[Citas de artículos LFCE aplicables] `[model knowledge — verify]`

**Información faltante para un análisis definitivo:**
[Qué datos no se tienen y cómo afectan la conclusión]

**Una pregunta que haría y que no está en mi checklist:** [observación de segundo orden]
```

### Paso 6: árbol de decisión

> **¿Qué sigue?**
> 1. **Notificar la concentración** — te ayudo a preparar la información necesaria para la notificación ante la CNA (el Art. 89 LFCE establece el contenido mínimo).
> 2. **Redactar respuesta a requerimiento de la CNA** — si ya hay un procedimiento abierto, `/regulatorio-legal-mexico:respuesta-regulador` lo maneja.
> 3. **Revisar el programa de cumplimiento** — si el triaje identificó brechas en la política interna de competencia, puedo hacer una revisión estructurada.
> 4. **Escalar a especialista** — redacto una nota de escalamiento para el Director Jurídico o despacho externo con los hechos clave y la clasificación de riesgo.
> 5. **Documentar y esperar** — el análisis queda archivado; revisitar si la operación avanza o si la CNA inicia investigación.

---

*Esto no es recomendación legal ni consultoría jurídica. La inteligencia artificial no sustituye la inteligencia humana. En caso de un problema legal, consulta a tu abogado de confianza. Para servicios de automatización legaltech o uso comercial de esta tecnología, escribe a wario@soft.law*
