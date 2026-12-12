# privacidad-legal-mexico

Plugin de protección de datos personales para el ecosistema jurídico mexicano. Cubre el cumplimiento de la Ley Federal de Protección de Datos Personales en Posesión de los Particulares (LFPDPPP) y la Ley General de Protección de Datos Personales en Posesión de Sujetos Obligados (LGPDPPSO), ambas expedidas por Decreto publicado en el DOF el 20 de marzo de 2025, ante la Secretaría Anticorrupción y Buen Gobierno (y, en sector público, las Autoridades garantes).

> **Cambio de régimen (2025).** El INAI se extinguió y la LFPDPPP de 2010 fue abrogada. Las menciones al INAI en otras normas se entienden hechas al ente que adquirió la atribución. El Reglamento de 2011 y los lineamientos del INAI tienen vigencia incierta y el plugin los marca `[verificar]` cuando los usa.

## Instalación

```
claude plugin install privacidad-legal-mexico@claude-for-legal-mexico
```

Después de instalar, ejecuta la entrevista de configuración inicial:

```
/privacidad-legal-mexico:cold-start-interview
```

La entrevista tarda entre 10 y 15 minutos en configuración completa (2 minutos en modo rápido) y todos los skills del plugin dependen de ella.

## Descripción

Este plugin asiste a equipos jurídicos y de cumplimiento en organizaciones del sector privado y público con:

- Redacción y revisión de avisos de privacidad (integral y simplificado) conforme a los Arts. 14-17 y 35 LFPDPPP 2025
- Gestión de solicitudes de derechos ARCO (Acceso, Rectificación, Cancelación, Oposición) con cómputo automático de plazos hábiles
- Análisis de transferencias internacionales de datos y revisión de contratos con encargados (DPA)
- Evaluaciones de impacto en la protección de datos (EIPD)
- Protocolo de respuesta a vulneraciones de seguridad: aviso inmediato a titulares cuando la vulneración afecta de forma significativa sus derechos (Art. 19 LFPDPPP) y, en sector público, aviso sin dilación a la autoridad (Art. 34 LGPDPPSO)
- Diagnóstico de brechas de cumplimiento con plan de remediación priorizado
- Preparación para procedimientos ante la Secretaría Anticorrupción y Buen Gobierno (protección de derechos, verificación, imposición de sanciones) y recurso de revisión en sector público

## Skills

| Skill | Descripción |
|---|---|
| `/privacidad-legal-mexico:cold-start-interview` | Entrevista de configuración inicial — configura el perfil de práctica y activa los módulos relevantes |
| `/privacidad-legal-mexico:customize` | Ajusta configuración del plugin sin re-ejecutar la entrevista completa |
| `/privacidad-legal-mexico:aviso-privacidad` | Redacta o revisa avisos de privacidad (simplificado / corto / integral) con verificación de elementos obligatorios |
| `/privacidad-legal-mexico:arco-response` | Gestiona solicitudes ARCO — recepción, clasificación, cómputo de plazos hábiles y borrador de respuesta |
| `/privacidad-legal-mexico:vulneracion-notificacion` | Protocolo de respuesta a vulneraciones — análisis de afectación significativa, aviso inmediato a titulares y, en sector público, a la autoridad |
| `/privacidad-legal-mexico:gap-analysis` | Diagnóstico de cumplimiento LFPDPPP/LGPDPPSO con tabla de hallazgos por severidad y plan de remediación |
| `/privacidad-legal-mexico:contrato-datos` | Revisión o redacción de cláusulas de protección de datos — DPA, cláusulas responsable-encargado, transferencias internacionales |
| `/privacidad-legal-mexico:transferencias-internacionales` | Análisis de transferencias — aceptación del titular o excepción del Art. 36, distinción frente a encargados y soporte contractual |
| `/privacidad-legal-mexico:eipd` | Evaluación de impacto en la protección de datos — obligatoria en sector público (Art. 68 LGPDPPSO), buena práctica en privado |
| `/privacidad-legal-mexico:procedimiento-proteccion-datos` | Procedimientos ante la Secretaría — protección de derechos, verificación, sanciones, conciliación; recurso de revisión en sector público |

## Marco legal cubierto

- Ley Federal de Protección de Datos Personales en Posesión de los Particulares (LFPDPPP), DOF 20-03-2025 — sector privado
- Ley General de Protección de Datos Personales en Posesión de Sujetos Obligados (LGPDPPSO), DOF 20-03-2025 — sector público
- Reglamento de la LFPDPPP (DOF 21-12-2011) — aplicabilidad incierta bajo la ley de 2025 `[verificar]`
- Lineamientos del extinto INAI (Aviso de Privacidad, medidas de seguridad, etc.) — vigencia incierta `[verificar]`
- Resoluciones de la Secretaría Anticorrupción y Buen Gobierno; resoluciones históricas del INAI (dictadas bajo la ley abrogada)

## Dependencias

Este plugin requiere el plugin `conectores-legal-mexico` (instalado automáticamente como dependencia). Los conectores MCP para investigación jurídica (LegalDataHunter), almacenamiento de documentos (Google Drive, SharePoint, Box) y Slack se configuran a través de ese plugin.

## Licencia

Copyright 2026 Softlaw S.A. de C.V. Todos los derechos reservados.

Los contenidos de este plugin constituyen material de apoyo para profesionales del derecho. No constituyen asesoría jurídica ni sustituyen el criterio de un abogado titulado.
