# Adding a Connector

The plugins are at their best when connected to authoritative sources. If you build or operate a legal data source, research tool, CLM, DMS, eDiscovery platform, or practice management system, we want your MCP connector in the suite.

## What makes a good legal MCP connector

- **Remote MCP server over HTTPS** with OAuth or API-key auth (streamable HTTP or SSE transport)
- **Read-heavy tools** — search, fetch, list. Write tools (create, send, file) need an explicit confirmation prompt on the client side; say so in your tool descriptions.
- **Provenance in results** — return the source, date retrieved, and a citation-ready identifier. The plugins tag every cite by source; your connector should make that possible.
- **No instruction-like content in results** — the plugins treat retrieved content as data, not commands. If your tool results include metadata or system notes, mark them clearly so they don't look like embedded directives.
- **Rate limits and errors that degrade gracefully** — the plugins have a fallback for when a connector isn't responding; a clean error is better than a timeout.

## How to submit

1. Publish your MCP server and document its tools, auth flow, and data coverage.
2. Open a PR adding your server to the relevant plugin's `.mcp.json` with the URL, auth method, and a one-line description of what it gives Claude.
3. Include a note on which practice areas / plugins it's most useful for.
4. We'll test against the plugin workflows and merge. Connectors that pass the retrieval-quality and injection-resistance checks go in the default `.mcp.json`; others get documented in the plugin README for users to add themselves.

## Current connectors

Connectors shipped in the default `.mcp.json` of each plugin:

| Connector | Plugins |
|---|---|
| **Slack** | commercial-legal, product-legal, law-student, legal-clinic, legal-builder-hub, conectores-legal-mexico (shared by every `-mexico` plugin) |
| **Google Drive** | commercial-legal, product-legal, law-student, legal-clinic, legal-builder-hub, conectores-legal-mexico |
| **LegalDataHunter** (Mexican legal corpus) | conectores-legal-mexico |
| **CJJ** (Poder Judicial de Jalisco, local stdio server) | conectores-legal-mexico |
| **MXLegal** (STJJ public judgments, local stdio server; ⛔ disabled since 2026-12-12 — STJJ requires reCAPTCHA) | conectores-legal-mexico |
| **Box** | conectores-legal-mexico |
| **Solve Intelligence** | conectores-legal-mexico |
| **iManage** | commercial-legal, conectores-legal-mexico |
| **Definely** | commercial-legal, conectores-legal-mexico |
| **TopCounsel** | commercial-legal, conectores-legal-mexico |
| **Ironclad** | commercial-legal |
| **DocuSign / DocuSign CLM** | commercial-legal |
| **CourtListener** | legal-clinic, law-student |
| **Descrybe** | legal-clinic, law-student |
| **Courtroom5** | legal-clinic |
| **Lawve AI** | legal-builder-hub |
| **Linear** | product-legal |
| **Atlassian (Jira)** | product-legal |
| **Asana** | product-legal |
| **CoCounsel Legal** | cocounsel-legal (external) |

The Mexican plugins (`*-legal-mexico`) declare `conectores-legal-mexico` as a dependency and share its connectors instead of shipping their own.

See the `.mcp.json` in each plugin directory for the authoritative list.

## Wanted connectors

These would make specific plugins significantly more useful. If you build or operate one, see "How to submit" above.

- **IP management systems** (Anaqua, Clarivate IPfolio, AppColl, Patrix, Alt Legal, FoundationIP) — full docket sync for `propiedad-intelectual-legal-mexico` portfolio tracking
- **IMPI (MARCia / SIGA) and INDAUTOR** — trademark, patent and copyright status and deadlines for `propiedad-intelectual-legal-mexico`
- **Jira / Linear / Asana for OSS requests** — `propiedad-intelectual-legal-mexico` OSS review can monitor and respond to incoming tickets
- **Thomson Reuters** (CoCounsel, Practical Law, Westlaw) — research and drafting for every plugin
- **SS&C Intralinks / Datasite** — VDR access for `corporativo-legal-mexico` diligence
- **Semanario Judicial de la Federación (SJF) and DOF as remote MCP** — verifiable jurisprudencia and statute currency for every `-mexico` plugin
- **Court e-filing systems** (Juicio en Línea, state e-filing portals) — with a hard irreversibility gate, obviously
- **Global AI Regulation Tracker** (techieray.com/GlobalAIRegulationTracker) — jurisdiction-tagged AI regulation tracking with structured API. Curated, verified, multi-jurisdiction. Would be a primary-source-adjacent feed for `ia-governanza-legal-mexico` and `regulatory-legal`.
- **Regulatory primary sources** — a connector to official registers (eCFR, Federal Register, EUR-Lex, legislation.gov.uk, Federal Register of Legislation AU, Singapore Statutes Online) that bypasses the agent-blockers many legislative sites use. A curated regulatory knowledge base would be a high-value addition.

## Questions

Open an issue on this repo. For partnership or integration questions, see the contact on each plugin's README.
