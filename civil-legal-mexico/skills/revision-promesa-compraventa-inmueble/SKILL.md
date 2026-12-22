---
name: revision-promesa-compraventa-inmueble
description: >
  Usar cuando el usuario pida revisar, marcar o evaluar una promesa de
  compraventa de inmueble ya redactada — promesa, "contrato privado de
  compraventa", "apartado", recibo de anticipo o preventa — antes de firmarla
  o de escriturar. Disparadores: "revisa esta promesa", "¿puedo firmar este
  contrato privado?", "qué riesgos tiene este apartado", "me piden anticipo por
  una casa". No usar para redactar una promesa nueva, para la escritura
  definitiva ni para arrendamientos.
argument-hint: "[pega el contrato o da la ruta]"
---

# /revision-promesa-compraventa-inmueble

## Propósito

Una promesa mal hecha falla de tres maneras: no es válida, no la firma quien debía, o ya hizo lo que solo debía prometer (entregó dinero y posesión) sin las protecciones de una compraventa. Esta skill busca esas tres fallas antes que cualquier otra cláusula y entrega señales; el abogado decide.

El derecho aplicable es el **código civil de la entidad donde está el inmueble**, no el del domicilio de las partes ni el Código Civil Federal.

## Paso 0: configuración y asunto

1. Leer el perfil activo (`.claude-legal/civil-legal-mexico/CLAUDE.md` del proyecto o `~/.claude/plugins/config/claude-for-legal/civil-legal-mexico/CLAUDE.md`). Si no existe o tiene `[PLACEHOLDER]`, detener y dirigir a `/civil-legal-mexico:entrevista-inicial-enfrio`. Si está configurado pero no tiene `## Compraventa y promesa`, continuar sin posiciones de casa y decirlo en la nota del revisor.
2. Si los espacios por asunto están habilitados, cargar el `matter.md` activo; su entidad prevalece sobre la del perfil.
3. Fijar la **entidad del inmueble** y el **lado que se representa** (promitente vendedor o promitente comprador). Si ni el contrato ni el usuario los revelan, preguntar antes de citar.
4. Leer `references/<entidad>.md` si existe. Hoy solo existe `references/jalisco.md`; seguir su tabla de etiquetas. Para otra entidad se conserva el checklist y cada cita se sustituye por `[VERIFICAR: <código civil de la entidad> — <tema>]`. Los artículos citados abajo son **de Jalisco**.
5. Leer el contrato completo con anexos. Si falta un anexo o no se puede abrir un archivo, decirlo.

## Paso 1: qué contrato es en realidad

El título no decide. Clasificar por lo que las partes pactaron:

| Lo que dice el texto | Figura | Consecuencia |
|---|---|---|
| Se obligan a celebrar después la compraventa | Promesa | Seguir con el checklist |
| "Vende" y "compra" hoy, con precio y entrega | Compraventa en documento privado | 🔴 falta escritura pública (arts. 1307, 1908) `[review]` |
| Promesa + entrega de posesión o de parte importante del precio | Promesa que ya ejecuta la venta | 🟠 La promesa solo genera obligaciones de hacer (art. 1836): señalar el riesgo de recalificación `[review]` y el fiscal del tema 6 |
| Una parte puede decidir si compra, pagando por ese derecho | Opción | Requiere escritura pública e inscripción con inmuebles (art. 1844) |
| Dinero para "apartar", sin elementos del contrato definitivo | Recibo de apartado | 🔴 no reúne el art. 1837; no obliga a escriturar `[review]` |

**Detener y derivar a especialista** si el inmueble es ejidal o comunal, si la parte compradora es extranjera y el inmueble está en zona restringida, o si es preventa de un desarrollador a un consumidor (contrato de adhesión, PROFECO): `[VERIFICAR]`.

## Paso 2: checklist

Severidad: 🔴 Bloqueante / 🟠 Alto / 🟡 Medio / 🟢 Bajo. Ante la duda, redondear arriba y marcar `[review]`.

### 1. Validez (art. 1837)

- ¿Está por escrito y lo firman todos los que deben (art. 1308)?
- ¿Contiene los elementos de la compraventa definitiva: inmueble identificado y precio cierto en dinero (art. 1850)? El precio no puede quedar al arbitrio de una parte (art. 1854).
- ¿Se limita a **cierto tiempo**? "Cuando las condiciones lo permitan", "en unos meses" o "al liberarse la hipoteca" sin fecha límite no son plazo cierto.
- ¿Las mismas partes ya se habían vendido este inmueble? Entonces la promesa está prohibida (art. 1895).
- 🔴 si falta cualquiera.

### 2. Quién firma por el lado vendedor

- **Cónyuge:** pedir estado civil, régimen y fecha de adquisición. Inmueble adquirido a título oneroso durante la sociedad legal es común aunque esté a nombre de uno (art. 288 fr. VI) y no puede obligarse ni venderse sin el consentimiento del otro (arts. 299-300). 🔴 si falta su firma.
- **Copropietarios (arts. 973-974):** si se promete el **inmueble completo**, firman todos, por sí o con poder; cada uno solo puede enajenar su parte alícuota y la notificación del derecho del tanto no suple la firma de los demás. Si se promete **solo una parte alícuota**, debe decirlo y constar la notificación (notario o judicial) y el vencimiento de los ocho días. 🔴 si falta.
- **Apoderado:** poder para **actos de dominio** (arts. 2206-2208), vigente y con datos. 🔴 si solo es para administrar.
- **Sucesión, menor, persona moral, fideicomiso:** exigir el documento que acredite facultades. 🔴 si no aparece.

### 3. Inmueble, título y gravámenes

- Folio real, escritura de adquisición, superficie, medidas y linderos. 🟠 si falta el folio real; 🔴 si el inmueble no es identificable.
- Hipoteca, embargo, litigio, arrendamiento u ocupantes: ¿están declarados, con monto, y se dice **quién los cancela, cuándo y con qué dinero**? 🔴 para la parte compradora si hay gravamen sin mecanismo de liberación.
- Adeudos de predial, agua y mantenimiento. 🟡 si no se declaran.

### 4. Precio, anticipo y forma de pago

- Precio, calendario, naturaleza de cada entrega (anticipo a cuenta de precio, depósito, arras) y qué pasa con ella en cada desenlace. 🟠 si no se dice.
- **Efectivo:** el pago de inmuebles en efectivo está prohibido desde 8,025 UMA (LFPIORPI art. 32 fr. I) `[VERIFICAR]`; su alcance al anticipo de una promesa es `[review]`. 🔴 si se pacta en efectivo y el valor de la operación rebasa el umbral.
- Parte compradora: anticipo proporcionado, preferentemente en depósito con el notario u otro tercero hasta verificar título y gravámenes.
- Crédito: si el saldo depende de un financiamiento, ¿hay condición y devolución del anticipo si no se autoriza? 🟠 si no la hay y se representa a la parte compradora.

### 5. Escritura definitiva

- Fecha límite, notario y quién lo elige, documentos que entrega cada parte, aviso para firmar.
- Consecuencia de no comparecer: el juez firma en rebeldía, **salvo** que el inmueble ya sea de un tercero de buena fe a título oneroso (art. 1838). La promesa no protege a la parte compradora frente a ese tercero: proponer opción en escritura pública inscrita, aviso cautelar vía notario `[VERIFICAR]` o acortar el plazo.
- Gastos de escritura y registro: por mitad salvo pacto (art. 1861) `[review]`. Cargar a la parte compradora el **ISR de la vendedora** es 🟠.

### 6. Posesión anticipada e impuesto

- En Jalisco, si se pacta posesión **o** pago total o parcial antes del contrato definitivo, la promesa puede causar **impuesto sobre transmisiones patrimoniales** desde ahora, a pagar en dos meses (Ley de Hacienda Municipal arts. 112 fr. III y 116) `[VERIFICAR]`. Hay una tesis aislada en tensión (registro 163424) `[review]`. 🟠 si el contrato no asigna este costo, o si lo carga a la parte representada sin prever su reembolso cuando la escritura no se firme por culpa de la otra.
- ¿A título de qué se entrega, quién paga servicios y daños, y cómo se devuelve si no se escritura? 🟠 si no se dice.

### 7. Incumplimiento y pena

- Pena mayor que la obligación principal (art. 1313): 🔴.
- Pena **más** daños y perjuicios (art. 1310), o pena **más** cumplimiento sin ser pena por retardo (art. 1316): 🔴.
- Sumar todo lo que pierde la parte que incumple (anticipo retenido + pena + daños): esa suma, no la cifra nominal, se compara con el límite `[review]`.
- Pena para una sola parte: 🟠 si es la representada.
- Si ya hubo posesión y pagos, comparar con la restitución mutua del art. 1903, que anula pactos más onerosos para la parte compradora `[review]`.
- Intereses: tope moratorio y prohibición de capitalizar (arts. 1976-1979).

### 8. Cierre

- Jurisdicción ajena al inmueble, a las partes y a la firma: 🟡 `[review]`; efectos procesales `[VERIFICAR: estatus CNPCF en <entidad>]`.
- Cesión de derechos, muerte o incapacidad, caso fortuito, notificaciones, testigos o ratificación de firmas: 🟡 si faltan.
- Datos personales de las partes → `/privacidad-legal-mexico:aviso-privacidad`.

El checklist es un piso: si el contrato tiene un problema que no aparece aquí, señalarlo.

## Formato de salida

```
⚠️ Nota del revisor
- Fuentes: [Jalisco: references/jalisco.md, Código Civil verificado [fecha de la referencia]; leyes fiscales, registral y antilavado por verificar | otra entidad: sin referencia verificada]
- Leído: [contrato completo, anexos: ... | lo que faltó]
- Marcado para tu criterio: [N elementos [review]]
- Vigencia: [...]
- Antes de confiar: [1-2 cosas]

---

[Encabezado de confidencialidad según el rol del perfil]

# Revisión de promesa de compraventa — [inmueble / partes]
**Lado que representa:** […]  **Entidad:** […]  **Precio:** […]  **Fecha límite para escriturar:** [… | no hay]

## Respuesta corta
[¿Firmar, firmar con cambios o no firmar? En 3-5 líneas, con la razón principal]

## Qué contrato es en realidad
[Resultado del Paso 1]

## Hallazgos
### [🔴/🟠/🟡] [Cláusula u omisión] — [tema]
> "[texto citado, si existe]"
**Problema:** […]
**Fundamento:** [artículo + etiqueta]
**Cambio propuesto:** [texto de cláusula listo para usar]

## Resumen
| # | Cláusula | Severidad | Problema | Fundamento |
|---|---|---|---|---|

## Antes de entregar dinero
[Documentos por pedir: certificado de gravámenes, escritura, acta de matrimonio, poder, adeudos]

**Una pregunta que haría y que no está en mi checklist:** […]
```

Ordenar por severidad. Cada artículo de Jalisco citado debe estar en `references/jalisco.md`; si no está, lleva `[model knowledge — verify]`. No presentar artículos del Código Civil Federal como fundamento.

Cerrar con el árbol de decisión:

> **¿Qué sigue?**
> 1. **Marcado de cambios** — versión corregida cláusula a cláusula desde tu lado.
> 2. **Rehacer la promesa** — con `/civil-legal-mexico:creacion-promesa-compraventa-inmueble`, si los 🔴 son estructurales.
> 3. **Carta a la contraparte** — puntos por negociar, en orden de prioridad.
> 4. **Solicitud de documentos** al cliente o a la contraparte.
> 5. **Escalar** — nota breve al [aprobador del perfil].

---

*Esto no es recomendación legal ni consultoría jurídica. La inteligencia artificial no sustituye la inteligencia humana. En caso de un problema legal, consulta a tu abogado de confianza. Para servicios de automatización legaltech o uso comercial de esta tecnología, escribe a wario@soft.law*
