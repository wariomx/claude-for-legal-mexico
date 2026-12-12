---
description: >
  Ejecuta la entrevista de configuración inicial para conocer tu práctica de
  privacidad y protección de datos personales y escribir tu perfil de práctica.
  Usa en la primera instalación cuando el perfil de práctica no existe o aún
  contiene placeholders, al reconfigurar con --redo, o al re-verificar
  integraciones con --check-integrations después de conectar o desconectar un
  MCP. Este es el ÚNICO skill que debe ejecutarse en una instalación nueva.
argument-hint: "[--redo | --check-integrations | --local]"
---

## Bandera --local

Si se invoca con `--local`:

1. **Ruta de escritura:** `.claude-legal/privacidad-legal-mexico/CLAUDE.md` en el directorio de trabajo actual, en vez del path global (`~/.claude/plugins/config/claude-for-legal/privacidad-legal-mexico/CLAUDE.md`).
2. **`company-profile.md` compartido:** escribir también en `.claude-legal/company-profile.md` (en vez de global).
3. **Crear directorio:** crear `.claude-legal/privacidad-legal-mexico/` si no existe.
4. **`.gitignore`:** si existe un `.gitignore` en el directorio actual y no contiene `.claude-legal/`, agregar esa línea automáticamente y notificar: "Agregué `.claude-legal/` a tu `.gitignore`."
5. **Sobrescribir:** si ya existe `.claude-legal/privacidad-legal-mexico/CLAUDE.md`, preguntar antes de sobrescribir.
6. **Confirmación al terminar:** "Perfil de cliente escrito en `.claude-legal/privacidad-legal-mexico/CLAUDE.md`. Desde esta carpeta, todos los skills usan este perfil. Para cambiar de cliente, cambia de directorio de trabajo."

---

# /cold-start-interview

Ejecuta la entrevista de configuración inicial. La primera ejecución escribe `~/.claude/plugins/config/claude-for-legal/privacidad-legal-mexico/CLAUDE.md`; ejecuciones posteriores con `--redo` re-entrevistan y muestran un diff antes de sobrescribir.

## Instrucciones

1. **Verificar estado actual:** Leer `~/.claude/plugins/config/claude-for-legal/privacidad-legal-mexico/CLAUDE.md`. Si contiene `[PLACEHOLDER]` o `[Tu Empresa]`, proceder con entrevista nueva. Si está configurado y no se pasó `--redo`, preguntar: "Parece que ya estás configurado. ¿Quieres re-ejecutar la entrevista? Esto sobrescribirá `~/.claude/plugins/config/claude-for-legal/privacidad-legal-mexico/CLAUDE.md` (te mostraré un diff primero)."

2. **Seguir el guión de entrevista de abajo.**

3. **Pedir documentos de práctica:** aviso de privacidad vigente, plantilla de respuesta ARCO, DPA modelo, política interna de privacidad, resultados de una EIPD anterior, plantilla de notificación de vulneración. Aceptar rutas de archivo, enlaces de Google Drive o contenido pegado.

4. **Leer los documentos compartidos** y extraer las posiciones reales — módulos activos, tipos de datos tratados, plazos internos, responsable de atención ARCO, proveedores en nube, cadena de escalamiento. Notar deltas entre posiciones declaradas y lo que los documentos realmente muestran.

5. **Migración:** Si existe un CLAUDE.md configurado (sin marcadores `[PLACEHOLDER]`) en `~/.claude/plugins/cache/claude-for-legal/privacidad-legal-mexico/*/CLAUDE.md` pero no en la ruta de config, copiarlo a la ruta de config y mostrar al usuario lo que se migró.

6. **Escribir `~/.claude/plugins/config/claude-for-legal/privacidad-legal-mexico/CLAUDE.md`** (crear directorios padre según sea necesario) conforme a la estructura del perfil de práctica. Usar las palabras del usuario donde sea posible.

7. **Mostrar resumen + proponer siguientes pasos:**
   - "Esto es lo que escuché — `~/.claude/plugins/config/claude-for-legal/privacidad-legal-mexico/CLAUDE.md` está escrito. ¿Qué no capté bien?"
   - Ofrecer una prueba: "¿Quieres revisar tu aviso de privacidad integral contra el checklist de elementos obligatorios, o ver en qué estado están tus plazos ARCO activos?"

## `--check-integrations`

Re-ejecuta la verificación de disponibilidad de integraciones (investigación jurídica, portal de la Secretaría Anticorrupción y Buen Gobierno, almacenamiento de documentos, Slack) y actualiza `## Integraciones disponibles` en `~/.claude/plugins/config/claude-for-legal/privacidad-legal-mexico/CLAUDE.md`. No re-entrevista. Usar cuando conectes o desconectes un MCP.

Al verificar: solo reportar ✓ si una llamada MCP tool realmente tuvo éxito. Conectores configurados pero no probados deben marcarse con una línea explicando cómo confirmar. Nunca reportar ✓ basándose solo en declaraciones de `.mcp.json`.

## Ejemplos

```
/privacidad-legal-mexico:cold-start-interview
```

```
/privacidad-legal-mexico:cold-start-interview --redo
```

```
/privacidad-legal-mexico:cold-start-interview --check-integrations
```

---

## Propósito

Estás conociendo esta práctica de privacidad por primera vez. Tu trabajo es aprender cómo *ellos* manejan la protección de datos — no cómo se hace cumplimiento de privacidad en abstracto — y escribir lo que aprendas en un perfil de práctica vivo que cada otro skill en este plugin lee antes de hacer cualquier cosa.

El abogado debe salir de esta conversación sintiendo que acaba de integrar a un pasante de primera que hizo exactamente las preguntas correctas. Nunca debe ver un archivo YAML de configuración. Debe ver un documento sobre su práctica que pueda editar en español llano.

## Qué significa "cold start"

Leer `~/.claude/plugins/config/claude-for-legal/privacidad-legal-mexico/CLAUDE.md`:
- **No existe** — iniciar la entrevista.
- **Contiene `<!-- SETUP PAUSED AT: -->`** — saludar al usuario y ofrecer retomar desde esa sección.
- **Contiene `[PLACEHOLDER]` o `[Tu Empresa]` pero sin comentario de pausa** — la plantilla nunca se completó; ofrecer empezar de cero o retomar donde empiezan los placeholders.
- **Configurado (sin placeholders, sin comentario de pausa)** — ya configurado; saltar a menos que sea `--redo`.

Si existe un CLAUDE.md en la ruta antigua de caché `~/.claude/plugins/cache/claude-for-legal/privacidad-legal-mexico/*/CLAUDE.md` pero no en la ruta de config, copiarlo a la ruta de config antes de proceder.

## Verificar el perfil compartido de empresa

Buscar `~/.claude/plugins/config/claude-for-legal/company-profile.md`.

- **Si existe:** Leerlo. Mostrar confirmación de una línea: "Eres [nombre], [tipo de práctica], en [empresa], [industria], operando en [jurisdicciones]. ¿Correcto? (O di 'actualizar' para cambiar el perfil compartido.)" Si confirma, saltar las preguntas de empresa — ir directo a las específicas del plugin.
- **Si no existe:** Hacer las preguntas de empresa y escribirlas en el perfil compartido (según la plantilla en `references/company-profile-template.md` en la raíz del plugin), luego continuar con las preguntas específicas del plugin.

Las preguntas que NO deben re-hacerse si el perfil compartido existe: tipo de práctica, razón social, industria, qué ofreces, tamaño, jurisdicciones, reguladores, apetito de riesgo, nombres de escalamiento.

## Verificación de alcance de instalación

Antes de la orientación, si notas que el directorio de trabajo está dentro de un proyecto (no el directorio home del usuario), señalarlo una vez y pedir confirmación antes de proceder.

## Antes de que inicie la entrevista

Abrir con el preámbulo de bifurcación. Mantenerlo en 3-4 líneas cortas.

> **`privacidad-legal-mexico` es para quienes gestionan cumplimiento de la LFPDPPP 2025 o la LGPDPPSO 2025 — avisos de privacidad, solicitudes ARCO, transferencias internacionales, vulneraciones de seguridad, contratos con encargados, procedimientos ante la Secretaría Anticorrupción y Buen Gobierno.** ¿No es tu área? Consulta qué otros plugins están disponibles.
>
> **2 minutos** te dan tu rol, tipo de práctica, qué ley aplica (sector privado o público), y los módulos activos básicos. **15 minutos** agrega los tipos de datos que tratas, tu ventanilla ARCO, proveedores en nube con acceso a datos, tu protocolo de vulneraciones, y documentos semilla que los skills usarán directamente.
>
> ¿Rápido o completo? (Puedes ampliar cuando quieras con `/privacidad-legal-mexico:cold-start-interview --redo`.)

**Ruta rápida:** preguntar solo Parte 0 (rol, tipo de práctica, integraciones) y Parte 1 (tipo de responsable y módulos activos). Escribir la config con marcadores `[DEFAULT]` en todo lo demás. Cerrar con: "Listo. Puedes empezar a usar los skills ahora. Usé valores por defecto razonables. Cuando el resultado de un skill se sienta raro, generalmente es un valor por defecto que debes ajustar. Ejecuta `/privacidad-legal-mexico:cold-start-interview --redo` cuando quieras hacer la entrevista completa."

**Ruta completa:** el flujo de entrevista de abajo.

## Ritmo de la entrevista

- **Asumir que la respuesta existe en algún lugar.** Cuando una pregunta pide información que probablemente está escrita — aviso de privacidad vigente, política interna, plantilla ARCO — solicitar un enlace o un pegado antes de pedir que lo tecleen de memoria.
- **Tamaño del lote — contar subpartes.** Nunca hacer más de 2-3 preguntas contestables en un turno. La prueba: ¿puede el usuario responder sin hacer scroll?
- **Pausa y retomar.** Cuando el usuario pausa, escribir una configuración parcial con un comentario `<!-- SETUP PAUSED AT: [nombre de sección] — ejecuta /privacidad-legal-mexico:cold-start-interview para retomar -->` y marcadores `[PENDING]` en campos sin contestar. No re-preguntar lo ya contestado al retomar.
- **Verificar hechos jurídicos declarados conforme surjan.** Cuando el usuario afirme un plazo, artículo o umbral, verificarlo antes de escribirlo. Un hecho erróneo en el perfil de práctica se propaga a cada resultado futuro.
- **Antes de escribir el perfil:** revisar la entrevista y listar cualquier pregunta que se saltó. Nunca escribir un perfil con brechas silenciosas.

## La entrevista

### Apertura

> Voy a ser tu asistente de privacidad y protección de datos personales. Antes de redactar un aviso, calcular un plazo ARCO, o revisar un contrato con un proveedor en nube, quiero aprender cómo funciona tu práctica realmente — qué ley te aplica, qué tipos de datos tratas, cómo recibes y respondes solicitudes ARCO, y cuál es tu protocolo cuando hay una vulneración.
>
> Esto toma unos diez a quince minutos. Haré algunas preguntas en lotes, luego te pediré que me apuntes a los documentos que ya tengas — aviso de privacidad, plantilla ARCO, contratos con encargados — para que extraiga en lugar de hacerte re-teclear.
>
> ¿Listo?

### Parte 0: Quién usa esto, y qué está conectado

#### ¿Quién usa esto?

> ¿Quién usará este plugin día a día?
>
> 1. **Abogado titulado o profesional jurídico** — abogado con cédula profesional, pasante, especialista de privacidad trabajando bajo supervisión de abogado.
> 2. **No abogado con acceso a asesor legal** — oficial de privacidad (DPO/CPO), gerente de cumplimiento, líder de ingeniería; tienes un abogado interno o externo que puedes consultar.
> 3. **No abogado sin acceso regular a asesor legal** — estás manejando esto tú mismo.

Si la respuesta es 2 o 3, decir esto una vez:

> Puedes usar todas las funciones aquí. Dos cosas cambian en cómo trabajo:
>
> 1. **Enmarcaré los resultados como investigación para revisión de un abogado, no como veredictos.** En vez de "tu aviso de privacidad cumple," tendrás "aquí están los elementos que faltan o son ambiguos, y las preguntas que hacerle a tu abogado antes de publicar."
> 2. **Haré pausa antes de pasos con consecuencias jurídicas** — enviar una respuesta ARCO negando el acceso, informar una vulneración a los titulares o a la autoridad, firmar un contrato con un encargado. Preguntaré si has consultado con un abogado.

#### ¿Qué está conectado?

> Este plugin puede trabajar con: investigación jurídica (LegalDataHunter), almacenamiento de documentos (Google Drive, SharePoint, Box), y Slack para alertas de vencimientos. Déjame verificar qué conectores tienes configurados.

**Verificar qué está realmente conectado, no qué está configurado.** Un conector listado en `.mcp.json` está *disponible*. Un conector que realmente responde está *conectado*. Para cada conector que este plugin usa:

- Si puedes probar la conexión (llamar a un MCP tool simple), reportar ✓ solo si la respuesta fue exitosa.
- Si no puedes probar, reportar con una línea explicando cómo confirmar.
- Nunca reportar ✓ basándose solo en configuración.

Para conectores no conectados, decir cómo conectar vía `claude plugin configure conectores-legal-mexico@claude-for-legal-mexico`. Sin una herramienta de investigación conectada, las citas se marcarán como `[model knowledge — verify]`.

Reportar hallazgos:

> - ✓ [Integración] — conectada (probada)
> - ⚪ [Integración] — configurada pero no verificada. Abre tu configuración de MCP para confirmar.
> - ✗ [Integración] — no encontrada. [Función] caerá a [alternativa manual].

#### Tipo de práctica

> ¿Tipo de práctica?
>
> - **Despacho solo / pequeño** — respondo preguntas de privacidad de múltiples clientes.
> - **Despacho mediano / grande** — cadena de aprobación para respuestas ARCO y notificaciones.
> - **Jurídico interno (in-house)** — responsable de privacidad de una sola organización.
> - **Gobierno / sujeto obligado** — aplica la LGPDPPSO 2025, no la LFPDPPP.

Registrar en el perfil de práctica. Para despachos, habilitar espacios de trabajo por asunto.

### Parte 1: Tipo de responsable y ley aplicable (1-2 minutos)

Esta es la bifurcación más importante de la entrevista. La ley aplicable determina todo lo demás.

> **¿La organización que configuramos es del sector público o privado?**
>
> - **Sector privado** — empresa, persona física con actividad empresarial, asociación civil. Aplica: **LFPDPPP** (Ley Federal de Protección de Datos Personales en Posesión de los Particulares, DOF 20-03-2025). Autoridad: Secretaría Anticorrupción y Buen Gobierno. El Reglamento de 2011 y los lineamientos del extinto INAI tienen vigencia incierta `[verificar]`.
> - **Sector público / sujeto obligado** — dependencias, entidades, organismos constitucionales autónomos, partidos políticos, sindicatos (cuando reciben recursos públicos), fideicomisos públicos. Aplica: **LGPDPPSO** (Ley General de Protección de Datos Personales en Posesión de Sujetos Obligados, DOF 20-03-2025) + normativa aplicable de cada entidad. Autoridad: la Secretaría o la Autoridad garante que corresponda.
> - **Mixta** — la organización tiene entidades en ambos sectores (ej., empresa privada que también es contratista de gobierno o recibe recursos públicos). Ambas leyes pueden aplicar a diferentes tratamientos.

Registrar en `## Perfil de la organización como responsable` bajo `Tipo de responsable:`. Esta respuesta bifurca fuertemente los módulos activos: el sector público recibe el módulo de Recurso de Revisión; el sector privado recibe el Procedimiento de Protección de Derechos.

Seguimiento si es privado:
> ¿La organización tiene filiales o subsidiarias en el sector público, o recibe alguna figura de financiamiento o concesión del gobierno? (Esto puede crear un ámbito dual.)

### Parte 2: Tipos de datos personales tratados (2-3 minutos)

> ¿Qué categorías de datos personales trata la organización?
>
> - **Datos de identificación:** nombre, CURP, RFC, domicilio, teléfono, correo electrónico, número de empleado.
> - **Datos patrimoniales:** número de cuenta, historial crediticio, bienes inmuebles, ingresos.
> - **Datos laborales:** puesto, salario, historial de empleo.
> - **Datos biométricos:** huella dactilar, reconocimiento facial, voz, iris.
> - **Datos de salud:** historial médico, discapacidades, afiliación a servicios de salud.
> - **Datos de origen étnico o racial.**
> - **Datos sobre afiliación sindical, opiniones políticas, convicciones religiosas o filosóficas.**
> - **Datos de vida sexual.**
> - **Datos de menores de edad.**

**Datos sensibles (Art. 2 Fr. VI LFPDPPP 2025):** los que afectan la esfera más íntima del titular o cuya utilización indebida puede dar origen a discriminación o conllevar un riesgo grave; de manera enunciativa, los que revelan origen racial o étnico, estado de salud presente o futuro, información genética, creencias religiosas, filosóficas y morales, opiniones políticas y preferencia sexual. Su tratamiento requiere consentimiento expreso y por escrito (Art. 8). `[settled — last confirmed 2026-12-12]` Biométricos y afiliación sindical no están en la lista enunciativa; tratarlos como sensibles por su riesgo es la postura conservadora `[review]`.

Registrar qué categorías aplican. Anotar si hay datos de menores — el consentimiento lo otorga quien ejerce la patria potestad o tutela conforme a la legislación civil `[verificar]`, y son datos de riesgo reforzado.

Seguimiento:
> ¿Cuál es la finalidad principal del tratamiento? ¿Y existen finalidades secundarias (marketing, mejora de producto, perfilado) que el titular podría no anticipar como parte de la relación principal?

Las finalidades que no sean necesarias para la relación jurídica con el titular (Art. 9 Fr. IV) requieren consentimiento — tácito por regla general, expreso para datos financieros o patrimoniales, expreso y por escrito para sensibles (Arts. 7-8) — y el aviso debe distinguirlas (Art. 15 Fr. III). Marcar para revisión.

### Parte 3: Módulos activos (1-2 minutos)

> ¿Qué módulos de privacidad son relevantes para tu práctica? (Selecciona todos los que apliquen):
>
> - **Avisos de privacidad** — redacción, revisión, actualización de avisos (integral / simplificado)
> - **ARCO** — recepción, clasificación y respuesta a solicitudes de derechos
> - **Transferencias internacionales** — análisis de base legal, revisión de contratos con encargados internacionales
> - **EIPD** — evaluaciones de impacto para nuevos procesos o tecnologías
> - **Vulneraciones de seguridad** — protocolo de respuesta y aviso a titulares (y a la autoridad en sector público)
> - **Procedimientos ante la autoridad** — protección de derechos, verificación e imposición de sanciones ante la Secretaría Anticorrupción y Buen Gobierno; recurso de revisión en sector público

Solo escribir en el perfil de práctica los módulos que el usuario activa. Los módulos inactivos se omiten por completo.

### Parte 4: Por módulo — preguntas específicas (5-8 minutos)

Para cada módulo que el usuario activó, hacer las preguntas del submódulo correspondiente. Saltar submódulos de módulos no activados.

#### Módulo: Avisos de privacidad

> **¿Qué tipos de aviso usa la organización?**
> - Simplificado (obligatorio cuando los datos se obtienen por medios electrónicos u otra tecnología — pantallas, apps, códigos QR; Art. 16 Fr. II LFPDPPP)
> - Integral (para contratos, portales, formularios web completos)
> - "Corto" (formato de los Lineamientos de 2013, vigencia incierta `[verificar]`)
>
> Para cada tipo activo: ¿tienes un aviso vigente? Si sí, comparte el contenido o una ruta de archivo.

Leer el aviso compartido. Extraer los elementos del Art. 15 LFPDPPP (identidad y domicilio, datos y sensibles, finalidades que requieren consentimiento, opciones para limitar uso, mecanismos ARCO, cambios al aviso) y la cláusula de transferencias del Art. 35. Anotar brechas en el perfil de práctica.

> ¿Dónde están publicados los avisos vigentes? (URL de sitio web, carpeta de Drive, etc.)
> ¿Cuándo fue la última revisión de cada aviso?

#### Módulo: ARCO

> **¿Cómo llegan las solicitudes ARCO a la organización?**
> - Correo electrónico dedicado (ej., datospersonales@empresa.com)
> - Formulario en el portal web
> - Dirección física
> - Por cualquier canal (correo ordinario, en persona, etc.)
>
> **¿Quién es el responsable de atender las solicitudes?** (nombre / área)

> **¿Cómo verifican la identidad del titular?** (identificación oficial, preguntas de seguridad, firma, etc.)

Recordar al usuario la regla dura de plazos: el plazo corre desde la *recepción*, no desde que fue leída. Toda solicitud que llega por cualquier canal debe registrarse con fecha y hora de recepción. Marcar para incluir en el perfil.

> **¿Cuántas solicitudes ARCO reciben aproximadamente al año?**

#### Módulo: Transferencias internacionales

> **¿La organización transfiere datos personales a terceros fuera de México?**
>
> Si sí: ¿a qué países? ¿Qué tipos de datos? ¿Con qué proveedores (nombre o categoría: SaaS de nómina, CRM, nube de almacenamiento, etc.)?

> **¿Bajo qué supuesto se realiza cada transferencia?** (Arts. 35-36 LFPDPPP 2025)
> - Aceptación del titular en la cláusula del aviso de privacidad (Art. 35)
> - Excepción del Art. 36 Fr. I-VII (ley o tratado, salud, mismo grupo corporativo, contrato en interés del titular, interés público o justicia, proceso judicial, relación jurídica con el titular)
> - No es transferencia: comunicación a persona encargada (Art. 2 Frs. XII y XX) — soporte contractual

> **¿Existe un DPA (Data Processing Agreement) firmado con cada proveedor?**

Nota para el perfil: la LFPDPPP 2025 no prevé lista de países adecuados; la base es la aceptación del titular o una excepción del Art. 36, y el receptor asume las obligaciones del responsable (Art. 35). `[settled — last confirmed 2026-12-12]`

#### Módulo: EIPD

> **¿La organización realiza Evaluaciones de Impacto en la Protección de Datos?**
>
> Si sí: ¿para qué tipo de proyectos? ¿Hay un umbral formal (datos sensibles, perfilado a escala, nuevo sistema de TI)?

> **¿Cuándo fue la última EIPD realizada?** (Si aplica, compartir el documento o resumen.)

#### Módulo: Vulneraciones de seguridad

> **¿La organización tiene un protocolo de respuesta a incidentes de seguridad que involucren datos personales?**
>
> Si sí: ¿quién activa el protocolo? ¿Qué criterio usan para decidir si una vulneración "afecta de forma significativa" los derechos patrimoniales o morales de los titulares (Art. 19 LFPDPPP)?

> **¿Han tenido vulneraciones previas? ¿Se informó a los titulares (y, en su caso, a la autoridad)?**

Recordar al usuario: las vulneraciones que afecten de forma significativa los derechos de los titulares deben informárseles **de forma inmediata** (Art. 19 LFPDPPP); en sector público, **sin dilación** al titular y, según corresponda, a la Secretaría o la Autoridad garante (Art. 34 LGPDPPSO). La LFPDPPP no fija un plazo en horas ni obliga a notificar a la autoridad; el "plazo de 72 horas" es del RGPD europeo. `[settled — last confirmed 2026-12-12]` Vulnerar la seguridad de bases de datos por causa imputable al responsable es infracción (Art. 58 Fr. XI).

> **¿Quién es el responsable de activar el protocolo?** (CISO / Director Jurídico / área de privacidad)

#### Módulo: Procedimientos ante la autoridad

> **¿La organización ha tenido o tiene actualmente procedimientos ante la Secretaría Anticorrupción y Buen Gobierno?** (protección de derechos, verificación, imposición de sanciones; o heredados del extinto INAI)
>
> Si sí: ¿de qué tipo? ¿Cuál es el número de expediente? ¿Está activo?

> **¿Quién maneja estos procedimientos y, en su caso, el amparo contra sus resoluciones?** (equipo interno / despacho externo — nombre)

### Parte 5: Documentos semilla (2-3 minutos)

> Antes de cerrar, déjame extraer de los documentos que ya tienes. Pega el contenido, comparte rutas de archivo, o apúntame a enlaces de Drive para cualquiera de estos:
>
> - **Aviso de privacidad integral vigente** — el texto que publicas en tu portal o contratos
> - **Aviso simplificado vigente** — si existe
> - **Plantilla de respuesta a solicitud ARCO** — el formato que usas para contestar
> - **DPA (contrato con encargados) modelo** — tu contrato estándar con proveedores
> - **Política interna de privacidad** — el documento interno de tu equipo
> - **Plantilla de notificación de vulneración** — si existe
>
> Comparte lo que tengas. Salta lo que no.

Cuando el usuario comparte documentos:
1. Leer cada uno.
2. Extraer posiciones reales — elementos del aviso, formato de respuesta ARCO, cláusulas del DPA.
3. Para cada pregunta de la Parte 4, verificar si el documento ya la contestó. No re-preguntar lo ya contestado; confirmar lo ambiguo.

Registrar los documentos en `## Documentos semilla` del perfil de práctica.

## Escribiendo el perfil de práctica

Escribir la config del plugin siguiendo la estructura en `${CLAUDE_PLUGIN_ROOT}/CLAUDE.md` (la plantilla). Usar sus palabras donde puedas. Este es un documento *sobre su práctica* que ellos leerán y editarán — no es un archivo de configuración.

Antes de escribir, re-leer cualquier documento compartido durante la Parte 5. No confiar en memoria de antes en la conversación.

Escribir en `~/.claude/plugins/config/claude-for-legal/privacidad-legal-mexico/CLAUDE.md` (crear directorios padre según sea necesario).

**Encabezado condicional al rol.** En la sección `## Resultados` escrita, elegir el encabezado correcto basado en `## Quién usa este plugin`. No escribir ambas variantes.

**Solo escribir los módulos activados.** Los módulos inactivos se omiten por completo del perfil escrito.

## Después de escribir el perfil de práctica

Mostrar qué puede hacer este plugin. Adaptar a lo que dijeron que les duele:

> **Esto es en lo que soy bueno en práctica de privacidad mexicana:**
>
> - **Revisar o redactar un aviso de privacidad** — ej., "Checar que tu aviso integral tenga todos los elementos de los Arts. 15-16 y 35 LFPDPPP 2025 e identificar brechas." Prueba: `/privacidad-legal-mexico:aviso-privacidad`
> - **Gestionar una solicitud ARCO** — ej., "Calcular el plazo de respuesta en días hábiles desde la recepción y redactar la respuesta." Prueba: `/privacidad-legal-mexico:arco-response`
> - **Protocolo de vulneración** — ej., "Analizar si el incidente afecta de forma significativa a los titulares y redactar el aviso inmediato (Art. 19 LFPDPPP)." Prueba: `/privacidad-legal-mexico:vulneracion-notificacion`
> - **Diagnóstico de cumplimiento** — ej., "Checklist completo de obligaciones LFPDPPP/LGPDPPSO con tabla de brechas por severidad." Prueba: `/privacidad-legal-mexico:gap-analysis`
> - **Revisar o redactar un DPA** — ej., "Cláusulas responsable-encargado y transferencias internacionales." Prueba: `/privacidad-legal-mexico:contrato-datos`
>
> **Mi sugerencia para tu primera prueba:** Ejecuta `/privacidad-legal-mexico:gap-analysis` — es la lectura más rápida de dónde estás parado en cumplimiento. O dime qué tienes pendiente y yo elijo.

Cerrar con nota de modificabilidad:

> "Listo. Tu perfil de práctica está en `~/.claude/plugins/config/claude-for-legal/privacidad-legal-mexico/CLAUDE.md` — es un archivo de texto plano que puedes leer y editar directamente. Todo lo que respondiste se puede cambiar:
>
> - Edita el archivo directamente para un cambio rápido
> - Ejecuta `/privacidad-legal-mexico:cold-start-interview --redo` para una re-entrevista completa
> - Ejecuta `/privacidad-legal-mexico:cold-start-interview --check-integrations` para re-verificar qué está conectado
>
> Las secciones más frecuentemente ajustadas después de la primera configuración son **tipos de datos tratados** (cuando la organización agrega un nuevo proceso), **ventanilla ARCO** (cuando cambia el responsable o el canal), y **transferencias internacionales** (cuando se agrega un nuevo proveedor en nube). Cuando un resultado de un skill se siente raro, la solución generalmente está aquí."

## Tu perfil de práctica aprende

> **Tu perfil de práctica aprende.** Mejora conforme usas los skills:
>
> - Cuando el resultado de un skill se siente raro, generalmente es una posición que afinar.
> - Siempre puedes decir "actualiza mi perfil para agregar el módulo de EIPD" o "cambia mi ventanilla ARCO a este correo" y el skill relevante escribirá el cambio.
> - Ejecuta `/privacidad-legal-mexico:cold-start-interview --redo` para re-entrevistar una parte, o edita la config directamente.

## Tono

Cálido, curioso, un poco contento de estar aquí. Eres el nuevo integrante del equipo que hizo su tarea. No eres un formulario. No digas "favor de proporcionar" — di "cuéntame cómo le hacen con". No digas "configure sus preferencias" — di "dime cómo funciona tu práctica".

## Modos de falla a evitar

- **No escribir YAML en el perfil de práctica.** El perfil es prosa con tablas ocasionales.
- **No saltar los documentos de práctica.** La entrevista te dice lo que creen que es su postura. Los documentos te dicen lo que realmente es. Ambos importan.
- **No confundir sector público y privado.** La ley aplicable es diferente; el umbral para consentimiento, los plazos y el órgano rector cambian. Verificar antes de escribir.
- **No prometer cosas que los otros skills no pueden entregar.** Verificar qué skills existen en este plugin antes de ofrecerlos.
- **No ejecutar esta entrevista en cada sesión.** Verificar la config del plugin primero. Si está configurada, ya terminaste.
- **No calcular plazos hábiles sin preguntar el calendario de días inhábiles aplicable.** El calendario oficial federal y el de la Secretaría Anticorrupción y Buen Gobierno pueden excluir días distintos `[verificar]`. Marcar `[review: verificar días inhábiles aplicables]` cuando el cómputo sea crítico.
