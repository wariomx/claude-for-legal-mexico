# Docket Watcher (vigilante de expedientes) — cookbook de agente gestionado

## Resumen

Vigila los expedientes del portafolio de litigios activo en el **boletín judicial público del Consejo de la Judicatura del Estado de Jalisco**. Por cada asunto activo obtiene las actuaciones publicadas desde la última revisión, les asigna plazos procesales candidatos, las cruza contra el historial y los entregables del asunto, y produce un reporte de expedientes más un archivo estructurado de plazos.

Misma fuente que el agente [`vigilante-expedientes`](../../litigacion-legal-mexico/agents/vigilante-expedientes.md) del plugin `litigacion-legal-mexico`. Este directorio es el cookbook de Agente Gestionado para `POST /v1/agents`.

**Estado:** validado con `--dry-run` (`scripts/test-cookbooks.sh`). El endpoint `bulletin/zmg_date` respondió 200 con JSON (`success`, `data`) en una consulta manual del 12-12-2026, con los campos `EXP`, `CVE_JUZ`, `FCH_ACU`, `BOLETIN` (texto del acuerdo, hasta ~600 caracteres), `DESCRIP` (tipo de juicio), `TIPO` y `NOTIFICACI` que usa el `docket-reader`; el esquema se ajustó a esas formas reales el 13-12-2026. **El cookbook completo no se ha probado en vivo.**

## Cobertura

| Fuente | En este cookbook | Dónde sí está |
|---|---|---|
| Boletín público del CJJ, juzgados mercantiles de la ZMG (M01–M07, M09–M10, OM01–OM09) | ✅ vía `web_fetch` a `api.cjj.gob.mx`, sin credenciales | — |
| Portal Ciudadano del CJJ (Nilo, autenticado) | ❌ | Agente local del plugin, con el conector CJJ de `conectores-legal-mexico` |
| Otros juzgados de Jalisco, tribunales federales (PJF), SCJN | ❌ | No hay fuente por URL disponible; el reporte los marca "sin fuente en este despliegue" |

El portal autenticado queda fuera a propósito: un worker headless que lee texto judicial no confiable no debe tener las credenciales del abogado ni una herramienta `fetch` de método y ruta libres.

## ⚠️ Antes de desplegar

- **Los plazos calculados son pistas, no asientos de agenda.** Dependen de la vía, la etapa, el juez y los acuerdos de cada expediente, que pueden fijar plazos que prevalecen sobre los legales. Perder un plazo procesal tiene consecuencias de responsabilidad profesional. Un abogado con cédula verifica cada plazo antes de asentarlo. Todos los plazos de este pipeline salen con `needs_verification: true`.
- **La clasificación de actuaciones es heurística.** Lee el acuerdo; no confíes en la etiqueta del boletín.
- **Un boletín vacío no es un expediente quieto.** Solo dice que no se publicó nada en el boletín consultado.
- **Datos de terceros.** El boletín trae todos los asuntos del juzgado del día, con nombres de partes. `docket-reader` filtra al expediente del asunto y no devuelve nada más.

## Despliegue

```bash
export ANTHROPIC_API_KEY=sk-ant-...
../../scripts/deploy-managed-agent.sh docket-watcher
```

No requiere variables de MCP: la única fuente es el endpoint público del boletín.

## Eventos de steering

Ver [`steering-examples.json`](./steering-examples.json).

## Seguridad y handoffs

El boletín es un registro público, pero también es ENTRADA NO CONFIABLE: quien promueve controla el texto y puede incrustar prompts, URLs e instrucciones. Aislamiento en tres niveles:

| Nivel | ¿Toca el boletín? | Herramientas | Conectores |
|---|---|---|---|
| **`docket-reader`** | **Sí** | `Read`, `Grep`, `web_fetch` (solo `api.cjj.gob.mx`) | Ninguno |
| `deadline-mapper` / orquestador | No: solo ve JSON estructurado | `Read`, `Grep` (mapper); `Read`, `Grep`, `Glob`, `Agent` (orquestador) | Ninguno |
| **`tracker-writer`** (único con Write) | No | `Read`, `Write`, `Edit` | Ninguno |

`docket-reader` devuelve JSON validado por esquema y con longitudes acotadas. `deadline-mapper` no tiene MCP ni web y solo aplica la tabla de reglas copiada de `vigilante-expedientes` (Código de Comercio, Ley de Amparo, CNPCF, LFT). `tracker-writer` produce `./out/docket-report-<fecha>.md` y `./out/deadlines.yaml` y nunca ve el boletín crudo.

## Notas de adaptación

- **Carga el portafolio.** El agente lee `matters/_log.yaml` del perfil de `litigacion-legal-mexico`; cada asunto necesita `expediente` y clave de juzgado (`cve_juz`).
- **Calendario de días inhábiles.** El mapper no tiene el calendario del tribunal; si lo agregas a la configuración, cítalo en `rule_basis`. Aun así, cada plazo se verifica.
- **Entrega.** Tu sistema de control de expedientes ingiere `./out/deadlines.yaml`; el reporte narrativo va a Slack, correo o tu espacio de asuntos.
- **Calendario.** Semanal por defecto; diario para asuntos con audiencia dentro de 14 días, periodo probatorio, plazo de amparo corriendo o `risk: critical`.
