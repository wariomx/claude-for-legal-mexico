# conectores-legal-mexico

Infraestructura MCP compartida para los plugins de derecho mexicano. Conecta LegalDataHunter, ContextLex MX, Solve Intelligence, Slack, Google Drive, Box, iManage, TopCounsel, Definely, CJJ (Poder Judicial de Jalisco) y STJJ (Supremo Tribunal de Justicia de Jalisco) a los flujos de trabajo de los otros plugins.

## Por qué existe este plugin

Los cuatro plugins mexicanos (`corporativo-legal-mexico`, `litigacion-legal-mexico`, `propiedad-intelectual-legal-mexico`, y el que uses en el futuro) necesitan los mismos conectores. En lugar de pedirte que configures LegalDataHunter cuatro veces, este plugin los centraliza: configurar una vez, usar en todos.

## Servidores incluidos

### Servidores HTTP (sin instalación)

| Conector | Qué hace | Auth |
|---|---|---|
| **LegalDataHunter** | 16M+ documentos jurídicos mexicanos — SCJN, DOF, IMPI, INDAUTOR, SAT, legislación federal y estatal | API key (`legaldatahunter_api_key` en userConfig) |
| **ContextLex MX** | Legislación mexicana versionada con procedencia: artículo vigente a una fecha, versiones, avisos del DOF, validación de citas, tesis del SJF. Solo lectura | Cuenta propia en [ContextLex MX](https://contextlexmx.asteroitt.com/) + OAuth (autoriza en `/mcp`) |
| **Solve Intelligence** | Literatura patentaria, estándares SEP, análisis de reivindicaciones | Sin auth |
| **Slack** | Búsqueda de mensajes, lectura de canales | OAuth (autoriza en `/mcp`) |
| **Google Drive** | Búsqueda y lectura de documentos | OAuth (autoriza en `/mcp`) |
| **Box** | Gestión documental, VDR | OAuth (autoriza en `/mcp`) |
| **iManage** | Contenido gobernado de despachos | OAuth (autoriza en `/mcp`) |
| **TopCounsel** | Recomendaciones de despachos externos | Sin auth |
| **Definely** | Navegación estructural de contratos, definiciones, referencias cruzadas | OAuth (autoriza en `/mcp`) |

### Servidores stdio (incluidos, cero dependencias externas)

| Servidor | Qué hace | Auth |
|---|---|---|
| **CJJ** | Boletín judicial público y Portal Ciudadano del Consejo de la Judicatura de Jalisco — expedientes, actuaciones, acuerdos | Boletín: sin auth. Portal Ciudadano: credenciales CJJ |
| **MXLegal** | ⛔ No disponible desde el 12-12-2026: el STJJ exige reCAPTCHA (sentencias públicas del Supremo Tribunal de Justicia de Jalisco) | — |

## Configuración rápida

### 1. LegalDataHunter (fuentes jurídicas federales y estatales)

```bash
# La API key se guarda en userConfig (keychain del sistema)
# En Claude Code: /plugin settings → conectores-legal-mexico → legaldatahunter_api_key
```

O ejecutar `/conectores-legal-mexico:cold-start-interview` — el skill te guía paso a paso.

### 2. ContextLex MX (legislación versionada)

ContextLex MX exige una **cuenta propia**; el plugin solo trae la dirección del servidor, no un acceso compartido.

1. Crea tu cuenta en https://contextlexmx.asteroitt.com/
2. En Claude Code: `/mcp` → selecciona **ContextLex** → inicia sesión con esa cuenta.
3. Verifica con `/conectores-legal-mexico:cold-start-interview --check-integrations`.

Si ya conectaste ContextLex MX como conector de tu cuenta de claude.ai, Claude Code lo carga solo y aparece como **claude.ai ContextLex MX**; no hace falta iniciar sesión otra vez desde el plugin.

ContextLex MX lo opera un tercero independiente de Softlaw; sus condiciones de uso y precios son los de su sitio.

### 3. CJJ (expedientes del Poder Judicial de Jalisco)

El boletín público funciona sin credenciales. Para el Portal Ciudadano (expedientes completos):

```bash
# Registrarse en: https://nilo.cjj.gob.mx
# Guardar correo, contraseña y token público vía:
# /plugin settings → conectores-legal-mexico → cjj_email / cjj_password / cjj_public_token
```

### 4. MCPs HTTP con OAuth

ContextLex MX, Slack, Google Drive, Box, iManage y Definely usan OAuth. Una vez que el `.mcp.json` está cargado:

```
/mcp   →   seleccionar el conector   →   autenticar
```

**ContextLex MX y documentos del cliente:** su herramienta `review_foundations` recibe el texto completo de contratos o escritos. Claude no debe enviarle documentos del cliente sin tu consentimiento expreso; sin él, solo valida citas sueltas.

### 5. Verificar conectividad

```
/conectores-legal-mexico:cold-start-interview --check-integrations
```

Prueba cada conector con una llamada real y reporta ✓ / ✗ / ⚪ (configurado pero no probado).

## Dependencia

Este plugin es una dependencia de:

- `corporativo-legal-mexico`
- `litigacion-legal-mexico`
- `propiedad-intelectual-legal-mexico`

Si instalas cualquiera de los tres, este plugin ya está incluido. No necesitas instalarlo por separado.

## Licencia

PolyForm Noncommercial 1.0.0 — uso académico, no-profit y gobierno es libre. Uso comercial: contactar wario@soft.law.
