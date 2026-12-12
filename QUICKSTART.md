# Inicio rápido

**60 segundos.** Esto te deja usando tus plugins de derecho mexicano.

## Instalar en Claude Cowork

1. [Instala Claude Desktop](https://claude.com/download)
2. Obtén acceso a Claude Cowork
3. Sigue las instrucciones del video (muestra los plugins originales en inglés; el proceso es el mismo para los plugins de México):

https://github.com/user-attachments/assets/51394f0a-5277-4fe2-b81c-5c5e9ac876b5

## Instalar en Claude Code

1. **Abre Claude Code** (en tu terminal) o **Claude Cowork** (la aplicación de escritorio). ¿No sabes cuál tienes? Si tienes una ventana de terminal con Claude adentro, es Claude Code.

2. **Agrega el marketplace.** En Claude Code escribe `/plugin marketplace add ` (con un espacio al final), luego **arrastra la carpeta descomprimida `claude-for-legal-mexico` a la ventana de la terminal** — se llenará la ruta. Presiona Enter.

   (O escribe la ruta completa: `/plugin marketplace add /Users/tu-usuario/Desktop/claude-for-legal-mexico`)

   El marketplace debe quedar registrado como **`claude-for-legal-mexico`**. El nombre `claude-for-legal` está reservado para el marketplace oficial de Anthropic y Claude Code rechaza una carpeta local con ese nombre.

3. **Instala tu plugin.** Elige el que corresponde a tu práctica en la tabla de abajo:
   ```
   /plugin install litigacion-legal-mexico@claude-for-legal-mexico
   ```
   `conectores-legal-mexico` se instala automáticamente como dependencia de cualquier plugin de México.

4. **⚠️ Reinicia Claude Code.** Ciérralo y vuelve a abrirlo. Este paso no es opcional — el plugin no está activo hasta que reinicias.

5. **Configura los conectores.** Sin una fuente de investigación, toda cita se marca como no verificada.
   Dentro de Claude Code:
   ```
   /plugin configure conectores-legal-mexico@claude-for-legal-mexico
   ```
   O desde la terminal: corre el comando, pega un objeto JSON con los valores y termina con Ctrl-D (así la clave no queda en el historial del shell):
   ```
   claude plugin configure conectores-legal-mexico@claude-for-legal-mexico --values-stdin
   {"legaldatahunter_api_key": "sk-..."}
   ```
   Para ver qué valores faltan: `claude plugin configure conectores-legal-mexico@claude-for-legal-mexico`.

   Son cuatro valores, todos opcionales:
   - `legaldatahunter_api_key` — búsqueda en SCJN, Semanario Judicial, DOF, IMPI, SAT y legislación federal y estatal. Obtén tu clave en [legaldatahunter.com](https://legaldatahunter.com).
   - `cjj_email`, `cjj_password`, `cjj_public_token` — solo si litigas en Jalisco (Portal Ciudadano del Consejo de la Judicatura).

   Las claves se guardan en el llavero del sistema, no en archivos ni en variables de entorno.

6. **Corre la configuración.** Toma ~5 minutos (rápida) o ~20 minutos (completa).
   ```
   /conectores-legal-mexico:setup-completo
   ```
   Pregunta empresa, industria y jurisdicción una sola vez y configura los plugins en secuencia. Si solo instalaste uno, puedes correr su propia entrevista: `/<plugin>:cold-start-interview`.

## Instala con alcance de usuario, no de proyecto

Al correr `/plugin install`, puede preguntarte si instalar solo para este proyecto o para todos los proyectos (alcance de usuario). **Elige alcance de usuario.**

Parece contraintuitivo: el alcance de proyecto se siente más seguro. Pero impide que el plugin lea archivos fuera de la carpeta del proyecto — tus apuntes en Descargas, tu contrato en Documentos, el expediente del cliente en Dropbox. La mayoría de las skills necesitan leer tus archivos. El alcance de usuario no le da al plugin acceso adicional: solo puede leer los archivos que le señalas o que están en la carpeta actual. Simplemente funciona desde cualquier carpeta en lugar de una sola.

Si ya instalaste con alcance de proyecto y quieres cambiar: `/plugin uninstall <plugin>`, luego `/plugin install <plugin>@claude-for-legal-mexico` desde tu carpeta de inicio.

## ¿Qué plugin es para mí?

| Eres… | Instala… | Primer comando |
|---|---|---|
| Abogado(a) corporativo / F&A | `corporativo-legal-mexico` | `/corporativo-legal-mexico:revision-contratos` |
| Abogado(a) civil / inmobiliario | `civil-legal-mexico` | `/civil-legal-mexico:revision-arrendamiento` |
| Litigante (despacho o jurídico interno) | `litigacion-legal-mexico` | `/litigacion-legal-mexico:matter-intake` |
| Abogado(a) laboral / RR. HH. | `laboral-legal-mexico` | `/laboral-legal-mexico:termination-risk` |
| Abogado(a) de privacidad / oficial de datos | `privacidad-legal-mexico` | `/privacidad-legal-mexico:aviso-privacidad` |
| Abogado(a) de propiedad intelectual | `propiedad-intelectual-legal-mexico` | `/propiedad-intelectual-legal-mexico:clearance` |
| Abogado(a) regulatorio / cumplimiento | `regulatorio-legal-mexico` | `/regulatorio-legal-mexico:dof-digest` |
| Abogado(a) fiscal | `fiscal-legal-mexico` | `/fiscal-legal-mexico:sat-discrepancy` |
| Abogado(a) de seguros y fianzas | `seguros-legal-mexico` | `/seguros-legal-mexico:poliza-review` |
| Responsable de gobernanza de IA | `ia-governanza-legal-mexico` | `/ia-governanza-legal-mexico:use-case-triage` |

El marketplace también incluye los plugins originales en inglés para derecho estadounidense (`commercial-legal`, `privacy-legal`, `product-legal`, `regulatory-legal`, `ai-governance-legal`, `law-student`, `legal-clinic`, `legal-builder-hub`). Ver [README.md](README.md).

## Qué estás instalando

Cada plugin aprende tu forma de trabajar mediante una entrevista de configuración, la guarda en un perfil de práctica (`~/.claude/plugins/config/claude-for-legal/<plugin>/CLAUDE.md`), y todas sus skills lo leen. El perfil es tuyo — edítalo, vuelve a correr la configuración, o pídele a una skill que lo actualice con `/<plugin>:customize`.

**Toda salida es un borrador para revisión del abogado.** Los plugins señalan lo que no saben con certeza, marcan la fuente de cada cita (ley, artículo, fracción; tesis con Registro Digital) y piden confirmación antes de cualquier acción irreversible. Un abogado revisa, verifica y asume la responsabilidad. Los plugins hacen esa revisión más rápida; no la reemplazan.

## Qué incluye

10 plugins de práctica para derecho mexicano, un plugin de conectores compartidos (LegalDataHunter, CJJ, Slack, Google Drive, Box, iManage y otros) y cookbooks de agentes gestionados. La referencia completa está en [README.md](README.md).

## ¿Atorado?

- **"Command not found" (comando no encontrado)** después de instalar → te saltaste el paso 4. Reinicia Claude Code.
- **"Corre la configuración primero"** → corre `/<plugin>:cold-start-interview` o `/conectores-legal-mexico:setup-completo` antes de cualquier otro comando.
- **Error de origen no confiable al agregar el marketplace** → lo registraste como `claude-for-legal`. Quítalo con `/plugin marketplace remove claude-for-legal` y agrégalo de nuevo desde la carpeta `claude-for-legal-mexico`.
- **Citas marcadas `[verify]` o `[verificar]`** → configura LegalDataHunter (paso 5). Sin él, cada cita proviene de los datos de entrenamiento, no de una base actualizada. Verifica siempre contra el Semanario Judicial y el DOF.
- **"No puedo leer [archivo]"** → casi siempre significa que el plugin tiene alcance de proyecto y el archivo está fuera de la carpeta. Ver "Instala con alcance de usuario" arriba.
- **El plugin no hace X** → revisa el README del plugin para ver sus skills, o prueba otro plugin de la tabla de arriba.
