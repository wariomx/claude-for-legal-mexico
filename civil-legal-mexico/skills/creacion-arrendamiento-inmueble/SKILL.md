---
name: creacion-arrendamiento-inmueble
description: >
  Usar cuando el usuario necesite que se redacte un contrato nuevo de
  arrendamiento de inmueble — casa, departamento, local, oficina, bodega, nave
  industrial o predio agropecuario. Disparadores: "hazme un contrato de renta",
  "redacta el arrendamiento del local", "voy a rentar mi departamento",
  "necesito un contrato con fiador". No usar para revisar un contrato ya
  redactado, para arrendamiento financiero ni para rentar muebles o vehículos.
argument-hint: "[datos de las partes, inmueble, destino, renta y plazo — o ejecuta y te los pido]"
---

# /creacion-arrendamiento-inmueble

1. Leer el perfil de práctica. Si no existe o tiene `[PLACEHOLDER]`, detener y dirigir a `/civil-legal-mexico:entrevista-inicial-enfrio`.
2. Preguntar y completar los datos: entidad y destino → partes → inmueble → plazo → renta → garantías.
3. Contrastar lo que pide el usuario con las reglas irrenunciables y avisar antes de redactar.
4. Leer la referencia de la entidad si existe; citar solo lo verificado ahí, y `[VERIFICAR]` en lo demás.
5. Llenar `assets/plantilla-arrendamiento.md`.
6. Entregar el contrato en PDF y una nota aparte con lo que el abogado debe revisar.

## Propósito

Redactar arrendamientos nuevos que resistan una revisión: que no contengan cláusulas que la ley tendrá por no puestas, y que resuelvan los puntos donde la regla supletoria no conviene al lado representado. Para un contrato ya redactado, usar `/civil-legal-mexico:revision-arrendamiento-inmueble`.

Rige el código civil de la **entidad donde está el inmueble**. Los artículos citados abajo son de Jalisco; para otra entidad se conserva el flujo y cada cita se sustituye por `[VERIFICAR: <código civil de la entidad> — <tema>]`.

Se entregan **dos documentos separados**: el contrato, limpio y listo para firma, y la nota al abogado. Artículos, etiquetas, advertencias y `[review]` nunca van en el contrato; van en la nota y, resumidos, en la respuesta.

## Paso 1: perfil y asunto

Leer `.claude-legal/civil-legal-mexico/CLAUDE.md` del proyecto o, si no existe, `~/.claude/plugins/config/claude-for-legal/civil-legal-mexico/CLAUDE.md`. Tomar rol, entidades, lado habitual, escalamiento y las posiciones de `## Arrendamiento` (depósito, incremento, fiador, pena, inscripción). Son los valores por defecto del contrato; si el usuario pide otra cosa, prevalece el usuario y la diferencia se anota. Si hay machote de casa, usarlo como base y verificar que contenga los campos de la plantilla.

Con espacios por asunto habilitados, cargar el `matter.md` activo y escribir las salidas en su carpeta.

## Paso 2: datos

Preguntar solo lo que falte, en un mensaje:

| Orden | Datos |
|---|---|
| **1. Marco** | Entidad del inmueble, lado representado y **destino** (habitación, comercio, industria, agropecuario): el destino cambia plazo máximo, inscripción y prórroga |
| **2. Partes** | Nombres o razón social, identificación, RFC, domicilio; título del arrendador; poder de quien firma; copropietarios |
| **3. Inmueble** | Ubicación, folio real, superficie, instalaciones, estado, inventario, uso de suelo; si es habitación, valor comercial y fiscal |
| **4. Plazo** | Inicio, duración, entrega, renovación |
| **5. Renta** | Monto, moneda, IVA, día y medio de pago, incremento, servicios, mantenimiento, predial |
| **6. Garantías** | Depósito, fiador u obligado solidario con inmueble identificado, póliza |

**Si el usuario no quiere o no puede contestar:** redactar de todos modos, con `[DATO FALTANTE: ...]` en cada hueco. No inventar **hechos**: nombres, fechas, domicilios, folios o la renta. Los **términos negociables** que falten (quién paga un gasto, días de aviso, monto de la pena) sí se proponen, y cada uno se declara en la nota.

**Detener y derivar** si es arrendamiento financiero (LGTOC), inmueble ejidal o comunal. Si hay opción de compra entre particulares, no usar esta plantilla: exige escritura pública, inscripción y contenido propio (arts. 2097-2113); explicarlo y derivar al abogado.

## Paso 3: lo que el usuario pide contra lo que la ley permite

Leer `../revision-arrendamiento-inmueble/references/ccj-jalisco-arrendamiento.md`, relativo a esta carpeta (en el plugin instalado: `${CLAUDE_PLUGIN_ROOT}/skills/revision-arrendamiento-inmueble/references/ccj-jalisco-arrendamiento.md`), y seguir su regla de etiquetas y de caducidad.

**Una cláusula contraria a una regla de esta tabla no se redacta, aunque el usuario la pida.** Se incluye la versión válida más cercana y la nota dice qué se pidió, por qué no se incluyó y qué se puso en su lugar.

| Si piden | Regla en Jalisco | Qué redactar |
|---|---|---|
| Renunciar a los avisos de terminación | Irrenunciables en plazo indefinido y tácita reconducción: 3 meses el arrendador, 1 mes el arrendatario, 9 meses en rústico (arts. 2035, 2143) | Vencimiento en fecha fija con entrega inmediata (arts. 2141, 2143 bis) y oposición anticipada a la reconducción |
| Quitar la prórroga al arrendatario cumplido | 1 año en habitación (art. 2044); ¼ del plazo original en comercio e industria (art. 2051). La revisión de este plugin trata su renuncia como 🔴, aunque el código no la prohíbe de forma expresa `[review]` | Omitir la renuncia y advertir el plazo real que puede durar el contrato. Incluirla solo si el abogado lo decide |
| Interés moratorio alto | Tope: natural más 50 %; sin capitalización; en inmuebles el exceso es nulo (arts. 1981 Bis, 2005 fr. VIII, 1974-1977, 1979) | Tasa anual dentro del tope. Sin interés natural pactado, redactar 9 % anual (el legal). Subir a 13.5 % (9 % más 50 %) es interpretación: ofrecerlo en la nota con `[review]` |
| Renunciar a reducción o rescisión por caso fortuito | Irrenunciable (arts. 2012-2013) | Procedimiento de aviso y peritos |
| Quedarse el depósito en automático | El saldo se devuelve; si hay un derecho contra el arrendatario, se deposita judicialmente (arts. 1995 fr. VIII, 2002, 2008) | Depósito para adeudos y daños, con liquidación; por separado, pena por salida anticipada |
| Pena por salida anticipada | No mayor que la obligación principal, proporcional a lo cumplido, y no junto con cumplimiento ni daños (arts. 1310, 1313-1316) | Según el lado: ver "Salida anticipada" abajo |
| Impedir que el arrendatario pague y conserve el contrato en juicio | Orden público (art. 1792) | No incluir |
| Mejoras sin reembolso en todo caso | En los supuestos del art. 2003 frs. II y III el reembolso procede aunque se pacte lo contrario (art. 2004) | Autorización escrita previa y destino de las mejoras, salvo esos supuestos |
| Vivienda de hasta 10,000 UMA con renta o plazo libres | Topes de renta y plazo de un año obligatorio solo para el arrendador (arts. 2041-2043) | Ajustar renta y plazo; si se desconoce el valor, pedirlo y marcar bloqueante |

El art. 1310 no está en la tabla de arrendamiento; está verificado en `../revision-promesa-compraventa-inmueble/references/jalisco.md`.

Si piden que la otra parte "renuncie a todo lo que se pueda", no redactar una renuncia genérica: incluir solo renuncias concretas y válidas (orden y excusión del garante, fuero) y listar en la nota las que quedan a decisión del abogado.

Si no es posible consultar al usuario antes de redactar, aplicar esta tabla, entregar el borrador y poner el aviso al inicio de la respuesta.

### Salida anticipada: depende del lado

En plazo fijo con renta periódica, quien devuelve antes debe **la totalidad del precio** (art. 2010 fr. III). Pactar una pena de pocos meses mejora la posición del arrendatario, no la del arrendador.

- **Representas al arrendador:** usar la variante de plazo obligatorio de la plantilla, salvo que el usuario pida permitir la salida; en ese caso, advertir el costo. Cobrar todas las rentas frente a los límites de la pena (arts. 1313-1316) es `[review]`.
- **Representas al arrendatario:** usar la variante con aviso y pena decreciente. Si el perfil fija una pena, ése es el monto inicial.
- **Vivienda de hasta 10,000 UMA:** el arrendatario puede salir en cualquier tiempo pagando hasta la desocupación (art. 2041). Usar siempre la variante de vivienda de la plantilla, sin pena ni plazo obligatorio para el arrendatario, sea cual sea el lado: lo más gravoso es nulo de pleno derecho (arts. 2042-2043). Si se desconoce el valor comercial, usar también esta variante y pedir el valor en la nota.

### Plazo e inscripción

| Destino | Máximo | Inscripción obligatoria si excede de | Fundamento |
|---|---|---|---|
| Habitación | 15 años | 5 años | art. 2039 |
| Comercio | 20 años | 8 años | art. 2045 |
| Industria | 25 años | 8 años | art. 2045 |
| Agropecuario | 25 años | 10 años | arts. 2054-2055 |

Si el plazo rebasa el umbral, incluir la cláusula de inscripción con responsable, plazo y costo.

### Puntos que la ley resuelve si el contrato calla

- **Garante:** su obligación termina al vencer el plazo salvo pacto (art. 2143). Al representar al arrendador, extenderla expresamente a prórroga, reconducción y entrega; al representar al arrendatario o al fiador, limitarla. Si el garante tiene cónyuge, pedir el régimen: el inmueble común no puede obligarse sin su consentimiento (art. 299, en la referencia de promesa); su alcance a la garantía personal es `[review]`.
- **Estado del inmueble:** sin descripción se presume bueno (art. 2018). Siempre acta e inventario.
- **Contenido mínimo:** las diez fracciones del art. 2023.
- **Copropiedad:** consentimiento de la mayoría de intereses (art. 1986).
- **Preferencia y tanto:** arts. 2025-2028; no prometer un derecho del tanto general.
- **Servicios, predial y mantenimiento:** decir quién paga cada uno.

## Paso 4: llenar la plantilla

Usar `assets/plantilla-arrendamiento.md`: sustituir cada `{{campo}}`; incluir los bloques `<!-- SI: condición -->` … `<!-- FIN -->` solo cuando se cumplan (si no se sabe, omitirlos y preguntarlo en la nota); eliminar todos los comentarios; renumerar cláusulas e incisos y **comprobar que cada referencia a otra cláusula sigue apuntando a la correcta**. Cantidades en número y letra.

## Paso 5: entregar

**Archivos**, en la carpeta del asunto o en el directorio de trabajo:

- `arrendamiento-<slug>.pdf` — el contrato. Con datos faltantes, el nombre termina en `-BORRADOR`.
- `nota-al-abogado-<slug>.md` — la nota. No se entrega a la contraparte.

**Cómo generar el PDF:** escribir el contrato como HTML con tamaño carta, márgenes de 2.5 cm y tipografía con serifa, y convertirlo con lo que ya haya en el equipo: la skill de PDF si está disponible, o un navegador en modo headless (`--headless --no-pdf-header-footer --print-to-pdf=<salida> <entrada.html>`). Escapar como HTML los datos del usuario. **No instalar programas** para esto. Comprobar que el PDF existe y no está vacío. Si no hay con qué convertir, entregar el HTML y decir que el PDF no se generó.

**Nota al abogado:**

```
⚠️ Nota del revisor
- Fuentes: [Jalisco: referencia de arrendamiento verificada [fecha de la referencia] | otra entidad: sin referencia verificada]
- Marcado para tu criterio: [N elementos [review]]
- Antes de confiar: [1-2 cosas]

[Encabezado de confidencialidad según el rol del perfil]

## Bloqueantes: no firmar hasta resolver
## Pendientes que no impiden firmar
## Lo que pediste y no incluí
| Petición | Por qué no | Qué puse | Fundamento |
|---|---|---|---|
## Decisiones que tomé por ti
## Datos faltantes
## Documentos por reunir
## Calendario
[Vencimiento, prórroga posible, ventana de preferencia, incremento, inscripción]
```

En la conversación: bloqueantes y peticiones no incluidas primero, luego las rutas de los archivos y el árbol de decisión:

> **¿Qué sigue?**
> 1. **Completar datos** — dame los faltantes y genero la versión para firma.
> 2. **Ajustar una cláusula** — plazo, incremento, garantía, pena.
> 3. **Revisión cruzada** — `/civil-legal-mexico:revision-arrendamiento-inmueble` desde el lado contrario.
> 4. **Registrar vencimientos** en `arrendamientos/registro.yaml`.
> 5. **Escalar** — nota breve al [aprobador del perfil].

IVA, retenciones y CFDI → `/fiscal-legal-mexico:cfdi-review`. Datos personales → `/privacidad-legal-mexico:aviso-privacidad`. Póliza o fianza de institución → `/seguros-legal-mexico:poliza-review`.

La leyenda siguiente va al pie de la nota y de la respuesta, no en el contrato para firma.

---

*Esto no es recomendación legal ni consultoría jurídica. La inteligencia artificial no sustituye la inteligencia humana. En caso de un problema legal, consulta a tu abogado de confianza. Para servicios de automatización legaltech o uso comercial de esta tecnología, escribe a wario@soft.law*
