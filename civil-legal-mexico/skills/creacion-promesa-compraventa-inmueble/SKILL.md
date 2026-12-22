---
name: creacion-promesa-compraventa-inmueble
description: >
  Usar cuando el usuario quiera vender o comprar un inmueble y necesite que se
  redacte la promesa, el "contrato privado" o el "apartado" antes de ir al
  notario. Disparadores: "hazme la promesa de compraventa", "necesito un
  contrato privado para vender mi casa", "quiero apartar un terreno", "redacta
  el contrato del anticipo". No usar para revisar un contrato ya hecho, para la
  escritura definitiva ni para arrendamientos.
argument-hint: "[datos de las partes, inmueble, precio y plazo — o ejecuta y te los pido]"
---

# /creacion-promesa-compraventa-inmueble

1. Leer el perfil de práctica. Si no existe o tiene `[PLACEHOLDER]`, detener y dirigir a `/civil-legal-mexico:entrevista-inicial-enfrio`. Si el asunto no revela la entidad del inmueble o el lado que se representa, preguntarlo antes de citar.
2. Preguntar y completar los datos necesarios, en este orden: partes → inmueble → precio → escritura → incumplimiento → anticipo y posesión.
3. Revisar los requisitos de validez: por escrito, elementos del contrato definitivo y plazo cierto. Si falta alguno, avisar antes de redactar.
4. Leer la referencia de la entidad si existe. Citar artículos solo si están verificados ahí; si no, escribir `[VERIFICAR]`.
5. Llenar `assets/plantilla-promesa.md` con los datos.
6. Entregar la promesa en PDF y una lista de lo que el abogado debe revisar.

## Propósito

Crear un contrato de promesa de compraventa de inmueble, en un archivo PDF, con los datos que entregue el usuario. Sirve para acuerdos nuevos; para un contrato ya redactado, usar `/civil-legal-mexico:revision-promesa-compraventa-inmueble`.

La promesa se rige por el derecho de la **entidad federativa donde está el inmueble**. Los artículos citados abajo son de Jalisco; para otra entidad se conserva el flujo y cada cita se sustituye por `[VERIFICAR: <código civil de la entidad> — <tema>]`.

Se entregan **dos documentos separados**: el contrato, limpio y listo para firma, y la nota al abogado. Artículos, etiquetas, advertencias y `[review]` nunca van en el contrato; van en la nota y, resumidos, en la respuesta.

## Paso 1: perfil y asunto

Leer `.claude-legal/civil-legal-mexico/CLAUDE.md` del proyecto o, si no existe, `~/.claude/plugins/config/claude-for-legal/civil-legal-mexico/CLAUDE.md`. Tomar rol del usuario, entidades, escalamiento y `## Compraventa y promesa` (machote de casa y posiciones); si el perfil está configurado pero no tiene esa sección, continuar sin posiciones de casa y decirlo en la nota. Con espacios por asunto habilitados, cargar el `matter.md` activo y escribir las salidas en su carpeta.

Si el perfil señala un machote de casa, usarlo como base en lugar de la plantilla y verificar que contenga todos los campos de ésta.

## Paso 2: datos

Preguntar solo lo que falte, agrupado en un mensaje:

| Orden | Datos |
|---|---|
| **1. Partes** | Nombres completos, identificación, CURP, RFC y domicilio; estado civil, **régimen matrimonial y nombre del cónyuge**; si firma un apoderado o representante, su poder |
| **2. Inmueble** | Entidad federativa, ubicación, superficie, medidas y linderos, **folio real**, escritura y **fecha de adquisición**, copropietarios, gravámenes, litigios, ocupantes, adeudos |
| **3. Precio** | Monto total, moneda, calendario y forma de pago; si depende de un crédito |
| **4. Escritura** | **Fecha límite**, notario, quién paga gastos e impuestos |
| **5. Incumplimiento** | Pena convencional para cada parte |
| **6. Anticipo y posesión** | Monto y momento del anticipo, quién lo guarda, cuándo se entrega la posesión |

**Si el usuario no quiere o no puede contestar:** redactar de todos modos, dejando `[DATO FALTANTE: ...]` en cada hueco del contrato. No inventar **hechos**: nombres, fechas, domicilios, folios o el precio. Los **términos negociables** que falten (quién paga un gasto, días de aviso, monto de la pena) sí se proponen, y cada uno se declara en la nota.

## Paso 3: validez, antes de redactar

Informar al usuario de cada bloqueante **al inicio de la respuesta**, antes de entregar el borrador:

| Verificar | Si falla |
|---|---|
| **Plazo cierto** (art. 1837) | "En unos meses" no sirve. Pedir una fecha; mientras no la haya, `[DATO FALTANTE: fecha límite para escriturar]` y marcar el borrador como no firmable |
| **Elementos del contrato definitivo** (arts. 1837, 1850, 1854) | Inmueble identificado y precio cierto en dinero que no dependa de una sola parte |
| **Firma del cónyuge** (arts. 288 fr. VI, 299, 300) | Inmueble adquirido a título oneroso durante la sociedad legal: el cónyuge comparece y consiente, aunque la escritura esté a nombre de uno. Incluir su bloque de firma aunque falte su nombre |
| **Copropietarios** (arts. 973-974) | **Inmueble completo:** firman todos los copropietarios, por sí o con poder; la notificación del derecho del tanto no suple su firma. **Solo la parte alícuota de quien promete:** el contrato lo dice expresamente, y se acredita la notificación del derecho del tanto (notario o judicial) y el vencimiento de los ocho días |
| **Apoderado** (arts. 2206-2208) | Poder para actos de dominio |
| **Compraventa previa entre las mismas partes** (art. 1895) | Promesa prohibida: **no redactar**; explicar y derivar al abogado |
| **Ejidal o comunal; comprador extranjero en zona restringida; desarrollador con consumidores** | **No redactar** con esta plantilla; derivar a especialista `[VERIFICAR]` |

## Paso 4: derecho aplicable

Leer `../revision-promesa-compraventa-inmueble/references/<entidad>.md`, relativo a esta carpeta (en el plugin instalado: `${CLAUDE_PLUGIN_ROOT}/skills/revision-promesa-compraventa-inmueble/references/<entidad>.md`). Hoy existe solo `jalisco.md`; respetar su tabla de etiquetas. No usar la numeración del Código Civil Federal ni la de otra entidad.

Resolver con esa referencia cinco decisiones de redacción:

1. **Anticipo y posesión.** Si se pacta alguno antes de la escritura, advertir dos cosas: la promesa solo genera obligaciones de hacer (art. 1836) y adelantar la venta abre la discusión sobre qué contrato es `[review]`; y en Jalisco puede causar **impuesto sobre transmisiones patrimoniales** desde la promesa, a pagar en dos meses (Ley de Hacienda Municipal arts. 112 fr. III y 116) `[VERIFICAR]`. El contrato debe decir quién lo paga. Ofrecer la alternativa: anticipo en depósito con tercero y posesión hasta la escritura.
2. **Pena.** Recíproca, no mayor que la obligación principal (art. 1313), y alternativa: pena **en lugar de** daños (art. 1310) y **en lugar de** cumplimiento, salvo por retardo (art. 1316). "Una buena pena" no es un monto: proponer uno y marcarlo `[review]`. Al representar a la parte compradora, advertir que la pena también limita lo que podrá reclamar si el inmueble se vende a un tercero, supuesto en que el art. 1838 le daría todos los daños: valorar excluir ese caso de la pena `[review]`.
3. **Protección frente a terceros.** Si el inmueble pasa a título oneroso a un tercero de buena fe, la promesa queda sin efecto (art. 1838). Al representar a la parte compradora, decirlo y ofrecer opción en escritura pública inscrita (art. 1844) o aviso cautelar vía notario `[VERIFICAR]`.
4. **Gastos.** Si las partes no los asignaron, proponer lo que más convenga al lado representado y decir en la nota cuál es la regla supletoria en la compraventa: por mitad (art. 1861) `[review]`.
5. **Medio de pago.** Transferencia. El pago en efectivo de inmuebles está prohibido desde 8,025 UMA (LFPIORPI art. 32 fr. I) `[VERIFICAR]`.

## Paso 5: llenar la plantilla

Usar `assets/plantilla-promesa.md`:

- Sustituir cada `{{campo}}` por el dato o por `[DATO FALTANTE: ...]`.
- Los bloques `<!-- SI: condición -->` … `<!-- FIN -->` se incluyen solo cuando la condición se cumple. Si no se sabe si se cumple (gravamen, crédito), omitir el bloque y preguntarlo en la nota. Eliminar todos los comentarios, renumerar cláusulas e incisos, y comprobar que cada remisión interna siga siendo correcta.
- Las cantidades van en número y letra; las fechas, completas.
- Escribir "prometen celebrar", "se obliga a vender", nunca en presente "vende" o "transmite la propiedad" como efecto de este contrato.

## Paso 6: entregar

**Archivos**, en la carpeta del asunto o en el directorio de trabajo:

- `promesa-compraventa-<apellidos o slug>.pdf` — el contrato. Con datos faltantes, el nombre termina en `-BORRADOR`.
- `nota-al-abogado-<slug>.md` — la nota. No se entrega a la contraparte.

**Cómo generar el PDF:** escribir el contrato como HTML con tamaño carta, márgenes de 2.5 cm y tipografía con serifa, y convertirlo con lo que ya haya en el equipo: la skill de PDF si está disponible, o un navegador en modo headless (`--headless --no-pdf-header-footer --print-to-pdf=<salida> <entrada.html>`). Escapar como HTML los datos del usuario. **No instalar programas** para esto. Comprobar que el PDF existe y no está vacío. Si no hay con qué convertir, entregar el HTML y decir que el PDF no se generó y que puede guardarse desde "Imprimir → Guardar como PDF".

**Nota al abogado:**

```
⚠️ Nota del revisor
- Fuentes: [Jalisco: Código Civil verificado [fecha de la referencia]; leyes fiscales, registral y antilavado por verificar | otra entidad: sin referencia verificada]
- Marcado para tu criterio: [N elementos [review]]
- Antes de confiar: [1-2 cosas]

[Encabezado de confidencialidad según el rol del perfil]

## Bloqueantes: no firmar hasta resolver
## Decisiones que tomé por ti
[Cláusula, qué propuse, por qué, alternativa — con [review]]
## Riesgos para [lado representado]
[Cada uno con fundamento y etiqueta]
## Datos faltantes
## Documentos por reunir antes de entregar dinero
[Certificado de libertad de gravámenes, escritura, acta de matrimonio, poder, constancias de no adeudo]
```

En la conversación: bloqueantes primero, luego las rutas de los archivos y el árbol de decisión:

> **¿Qué sigue?**
> 1. **Completar datos** — dame los faltantes y genero la versión para firma.
> 2. **Ajustar una cláusula** — pena, anticipo, posesión, plazo.
> 3. **Convertirla en opción** en escritura pública, si preocupa que el inmueble pase a un tercero.
> 4. **Solicitud de documentos** a la otra parte.
> 5. **Escalar** — nota breve al [aprobador del perfil].

La leyenda siguiente va al pie de la nota y de la respuesta, no en el contrato para firma.

---

*Esto no es recomendación legal ni consultoría jurídica. La inteligencia artificial no sustituye la inteligencia humana. En caso de un problema legal, consulta a tu abogado de confianza. Para servicios de automatización legaltech o uso comercial de esta tecnología, escribe a wario@soft.law*
