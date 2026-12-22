---
name: cold-start-interview
description: >
  Configuración inicial de conectores — verifica conectividad de cada MCP con
  una llamada real, guía la configuración de LegalDataHunter API key y
  credenciales CJJ, y escribe el mapa de conectividad CLAUDE.md. Usar en
  instalación nueva, cuando falle un conector, o para re-verificar integraciones.
argument-hint: "[--check-integrations | --local]"
---

## Bandera --local

Si se invoca con `--local`:

1. **Ruta de escritura:** `.claude-legal/conectores-legal-mexico/CLAUDE.md` en el directorio de trabajo actual, en vez del path global.
2. **Crear directorio:** crear `.claude-legal/conectores-legal-mexico/` si no existe.
3. **`.gitignore`:** si existe un `.gitignore` en el directorio actual y no contiene `.claude-legal/`, agregar esa línea automáticamente y notificar: "Agregué `.claude-legal/` a tu `.gitignore`."
4. **Sobrescribir:** si ya existe `.claude-legal/conectores-legal-mexico/CLAUDE.md`, preguntar antes de sobrescribir.
5. **Confirmación al terminar:** "✓ Config de conectores escrita en `.claude-legal/conectores-legal-mexico/CLAUDE.md`. Esta carpeta usa su propio mapa de conectividad."

Útil cuando distintos proyectos de cliente usan diferentes conectores o API keys.

---

# /cold-start-interview

1. Verificar `~/.claude/plugins/config/claude-for-legal/conectores-legal-mexico/CLAUDE.md`. Si ya está poblado y no hay `--redo` ni `--check-integrations`, preguntar antes de sobrescribir.
2. Si `--check-integrations`: ir directo al paso 4 (verificación de conectividad) sin preguntas adicionales. Actualizar solo la tabla de estado y la fecha de última verificación. No sobrescribir el resto del CLAUDE.md.
3. Si primera ejecución o `--redo`: dar bienvenida breve y continuar.
4. Verificar cada conector con una llamada real. Reportar ✓ / ✗ / ⚪ honestamente.
5. Guiar la configuración de los conectores que fallan o no están configurados.
6. Escribir `~/.claude/plugins/config/claude-for-legal/conectores-legal-mexico/CLAUDE.md`.
7. Confirmar con el usuario y dar instrucciones para los conectores que requieren pasos manuales.

---

## Bienvenida (primera ejecución)

> **Este plugin centraliza los conectores MCP para todos los plugins de derecho mexicano.** Configura una vez, funciona en corporativo, litigación y PI.
>
> El proceso toma 3-5 minutos. Verificaré cada conector con una llamada real — no asumo que está conectado solo porque está en la configuración. Al final tendrás un mapa claro de qué funciona y qué necesita atención.

---

## Paso 1: LegalDataHunter

LegalDataHunter es la fuente primaria de jurisprudencia (SCJN), tesis, DOF, legislación federal y estatal, y resoluciones IMPI/INDAUTOR. La mayoría de los skills de investigación lo usan.

**Verificar si la API key ya está configurada:**
- Si `user_config.legaldatahunter_api_key` existe: intentar una búsqueda de prueba (`mcp__plugin_conectores-legal-mexico_LegalDataHunter__search` o equivalente con query "prueba"). Si responde → ✓. Si falla → ✗ con el error.
- Si no existe: indicar cómo obtenerla y cómo configurarla.

**Si no está configurada o falla:**

> **LegalDataHunter requiere una API key.** Para obtenerla:
> 1. Regístrate en legaldatahunter.com
> 2. En Claude Code: escribe `/plugin settings` → selecciona `conectores-legal-mexico` → ingresa la key en `LegalDataHunter API key`
> 3. La key se guarda en el keychain del sistema — no en texto plano.
>
> Una vez configurada, di "verificar LegalDataHunter" y re-pruebo.

Si el usuario proporciona la key durante esta conversación, intentar la llamada de prueba inmediatamente.

---

## Paso 2: CJJ (Poder Judicial de Jalisco)

Ejecutar `/conectores-legal-mexico:setup-cjj` (con `--local` si aplica) y seguir todas sus instrucciones. setup-cjj verifica el boletín, el token público y el Portal Ciudadano, guía la configuración de credenciales cuando faltan, y actualiza las filas de CJJ en el CLAUDE.md.

Al terminar setup-cjj, continuar con el Paso 3.

---

## Paso 3: MXLegal (STJJ)

**No probar: reportar ⛔ no disponible.** Desde el 12-12-2026 el backend público del STJJ exige reCAPTCHA y el conector está deshabilitado a propósito (sus herramientas responden con error sin hacer red). En el resumen de conectividad escribir: `MXLegal (STJJ) ⛔ no disponible — el STJJ exige reCAPTCHA; consulta manual`. No marcarlo como ✗ de red ni sugerir reinstalar Node.js.

---

## Paso 4: MCPs HTTP con OAuth

Los siguientes conectores requieren autorización OAuth del usuario. No se pueden probar automáticamente sin que el usuario haya autorizado — reportar ⚪ si no hay evidencia de autorización previa, y dar instrucciones.

Para cada uno:

**Slack:**
> Para autorizar Slack: `/mcp` → selecciona "Slack" → sigue el flujo de autorización. Una vez autorizado, di "verificar Slack" y confirmo.

**Google Drive:**
> Para autorizar Google Drive: `/mcp` → selecciona "Google Drive" → autoriza con tu cuenta de Google.

**Box:**
> Para autorizar Box: `/mcp` → selecciona "Box" → autoriza con tu cuenta de Box.

**iManage:**
> Para autorizar iManage: `/mcp` → selecciona "iManage" → authoriza con tus credenciales de iManage Cloud.

**Definely:**
> Para autorizar Definely: `/mcp` → selecciona "Definely" → autoriza con tu cuenta de Definely.

**ContextLex MX:**
> ContextLex MX (legislación mexicana versionada) requiere **una cuenta propia**:
> 1. Crea tu cuenta en https://contextlexmx.asteroitt.com/
> 2. `/mcp` → selecciona "ContextLex" → inicia sesión con esa cuenta.
> 3. Di "verificar ContextLex" y confirmo.
>
> ContextLex MX lo opera un tercero independiente de Softlaw; sus condiciones y precios son los de su sitio.

Si el usuario ya tiene ContextLex MX conectado en su cuenta de claude.ai, las herramientas aparecen como `mcp__claude_ai_ContextLex_MX__*`: probar con ese prefijo y, si responde, marcar ✓ con la nota "vía claude.ai" sin pedir un segundo inicio de sesión.

Prueba de ContextLex: `mcp__plugin_conectores-legal-mexico_ContextLex__resolve_instrument` con query `"LFT"`. ✓ si devuelve el `work` de la Ley Federal del Trabajo; ✗ con el error si falla (un 401 `invalid_api_key` significa que no hay autorización vigente: confirmar que el usuario creó su cuenta en https://contextlexmx.asteroitt.com/ e inició sesión en `/mcp`). No usar `review_foundations` como prueba: envía texto al proveedor.

Si el usuario confirma que autorizó alguno, intentar una llamada de prueba (búsqueda simple) y marcar ✓ o ✗ según el resultado.

**TopCounsel y Solve Intelligence** no requieren auth — intentar una llamada de prueba directamente.

---

## Paso 5: Configuración de Slack para alertas

Si Slack está ✓, preguntar:

> ¿En qué canal de Slack deben publicarse las alertas de los agentes (vigilante-expedientes, vigilante-renovaciones, dataroom-watcher)?
>
> Formato: `#nombre-del-canal` o `@usuario` para mensajes directos.

Guardar el canal en el CLAUDE.md bajo `Canal de destino`.

---

## Escribir el CLAUDE.md

Después de verificar todos los conectores, escribir:
`~/.claude/plugins/config/claude-for-legal/conectores-legal-mexico/CLAUDE.md`

Usando la plantilla en `${CLAUDE_PLUGIN_ROOT}/CLAUDE.md`, completar:
- Tabla de estado con ✓ / ✗ / ⚪ y fecha de hoy para cada conector
- Canal de Slack (si se configuró)
- Notas de conectividad para cada conector que falló

Fechar el encabezado del archivo con la fecha de hoy.

---

## Cierre

Mostrar resumen:

```
✓ Conectores activos: [lista]
✗ Fallaron: [lista con el problema específico]
⚪ No probados (requieren OAuth manual): [lista]

Para los conectores que fallaron:
[instrucción específica por conector]

Para re-verificar en cualquier momento:
/conectores-legal-mexico:cold-start-interview --check-integrations
```

Si todo está ✓: "Todos los conectores activos. Los plugins de derecho mexicano están listos para usar investigación jurídica conectada."

---

## Banderas

- `--check-integrations` — re-verificar conectividad sin re-hacer la entrevista. Actualiza solo la tabla de estado en CLAUDE.md.
- `--redo` — re-ejecutar la entrevista completa y sobrescribir CLAUDE.md.
