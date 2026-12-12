# Reg Monitor (monitor DOF) — cookbook de agente gestionado

## Resumen

Revisa el Diario Oficial de la Federación con un calendario, filtra las publicaciones según los sectores y reguladores que configuró el equipo, y escribe un resumen. Misma fuente que el agente [`monitor-dof`](../../regulatorio-legal-mexico/agents/monitor-dof.md) y la skill [`dof-digest`](../../regulatorio-legal-mexico/skills/dof-digest) del plugin `regulatorio-legal-mexico`. Este directorio es el cookbook de Agente Gestionado para `POST /v1/agents`.

**Fuente:** la API pública del SIDOF de la Secretaría de Gobernación (`sidof.segob.gob.mx`), JSON y sin autenticación. No usa MCP de terceros.

**Estado:** validado con `--dry-run` (`scripts/test-cookbooks.sh`). La forma del endpoint `dof/sidof/notas/DD-MM-AAAA` se comprobó con una consulta manual el 12-12-2026. **El cookbook no se ha probado en vivo.**

## ⚠️ Antes de desplegar

- **Cada elemento del resumen es una pista, no una conclusión jurídica.** El filtro de relevancia aplica la configuración del equipo, no criterio jurídico. Un abogado revisa cada resumen y decide si una publicación requiere acción, cambio de política o escalamiento.
- **La configuración es tu calibración, no la ley.** Si los "Módulos activos" o las secciones por regulador de tu perfil de `regulatorio-legal-mexico` están desactualizados, el filtro también.
- **Lo que no está en la lista de vigilancia no se reporta.** Un regulador o sector ausente de la configuración es un error de configuración, no del DOF.
- **Solo DOF.** Los periódicos oficiales estatales no están cubiertos salvo que agregues su host a la allowlist del `feed-reader`.

## Despliegue

```bash
export ANTHROPIC_API_KEY=sk-ant-...
../../scripts/deploy-managed-agent.sh reg-monitor
```

No requiere variables de MCP: la configuración del equipo se lee del perfil de `regulatorio-legal-mexico` en disco.

## Eventos de steering

Ver [`steering-examples.json`](./steering-examples.json). El barrido semanal usa el primer ejemplo.

## Seguridad y handoffs

El contenido del DOF es **entrada no confiable** para el agente. Aislamiento en tres niveles:

| Nivel | ¿Toca contenido no confiable? | Herramientas | Conectores |
|---|---|---|---|
| **`feed-reader`** | **Sí** | `Read`, `Grep`, `web_fetch` (solo `sidof.segob.gob.mx`) | Ninguno |
| `materiality-filter` / orquestador | No | `Read`, `Grep`, `Glob` (filtro); `Read`, `Grep`, `Glob`, `Agent` (orquestador) | Ninguno |
| **`digest-writer`** (único con Write) | No | `Read`, `Write`, `Edit` | Ninguno |

`feed-reader` devuelve JSON validado por esquema y con longitudes acotadas. `materiality-filter` es cómputo puro sobre ese JSON y la configuración de `regulatorio-legal-mexico` en disco. `digest-writer` produce `./out/reg-digest-<AAAA-MM-DD>.md` y emite un `handoff_request` para la entrega por Slack.

**Handoffs:** el orquestador enruta el `handoff_request` de `digest-writer` a un worker de envío de Slack con el canal de la configuración del equipo. El agente nunca envía mensajes de Slack por sí mismo.

## Notas de adaptación

- **Otras fuentes oficiales.** Para periódicos oficiales estatales, agrega su host a `allowed_hosts` en `subagents/feed-reader.yaml` y ajusta el plan de barrido del orquestador.
- **Canal de entrega.** Configura el canal del resumen en el perfil de `regulatorio-legal-mexico` antes del primer barrido programado.
- **Encabezado de producto de trabajo.** El `append` de `agent.yaml` antepone el encabezado del perfil; confírmalo con el titular del área jurídica.
- **Cadencia.** Semanal por defecto; diaria cuando hay una consulta de CONAMER abierta o un plazo regulatorio corriendo. El calendario vive en tu motor de flujo de trabajo.
