#!/usr/bin/env python3
"""Audita el registro de conectores contra los manifiestos y el texto del repo.

No hace peticiones de red ni llama servidores MCP. Compara
``conectores-legal-mexico/references/connectors.json`` con:

1. Cada servidor de cada ``.mcp.json`` del marketplace (y al revés).
2. Cada nombre ``mcp__...`` citado en agentes y skills de los plugins ``-mexico``:
   debe resolver a un servidor incluido (con el prefijo de plugin correcto) o a
   una entrada ``externo_opcional`` / ``fantasma`` del registro.
3. Comodines a mitad de nombre (``mcp__*__x``), que Claude Code no documenta.
4. Los ``allowed_hosts`` de ``web_fetch`` en los cookbooks: deben estar en el
   registro como ``api_directa``.

Sale con código 1 si hay errores. Las advertencias (estado ``roto``, entradas
``externo_opcional`` todavía autorizadas en ``tools:``) se informan sin fallar,
salvo con ``--estricto``.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

PLUGIN_ROOT = Path(__file__).resolve().parents[1]
REPO_ROOT = PLUGIN_ROOT.parent
DEFAULT_REGISTRY = PLUGIN_ROOT / "references" / "connectors.json"
MCP_REF_RE = re.compile(r"mcp__[A-Za-z0-9_*.\-]+?__[A-Za-z0-9_*]*")
TIPOS = {"mcp_http", "mcp_stdio", "externo_opcional", "fantasma", "api_directa", "planeado"}
ESTADOS = {"declarado", "configurable", "alcance_probado", "funcional_probado", "roto"}


class AuditError(RuntimeError):
    pass


def _load_object(path: Path, label: str) -> dict[str, Any]:
    # Mismo criterio que propiedad-intelectual-legal-mexico/scripts/check_connectors.py
    if path.is_symlink():
        raise AuditError(f"Se rechazó {label} enlazado simbólicamente: {path}")
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except OSError as exc:
        raise AuditError(f"No se pudo leer {label} {path}: {exc}") from exc
    except json.JSONDecodeError as exc:
        raise AuditError(f"JSON inválido en {label} {path}: {exc}") from exc
    if not isinstance(value, dict):
        raise AuditError(f"{label} debe contener un objeto JSON.")
    return value


def _sanitize(segment: str) -> str:
    # Regla de Claude Code: todo carácter fuera de [A-Za-z0-9_-] se vuelve "_".
    return re.sub(r"[^A-Za-z0-9_-]", "_", segment)


def _plugin_of(mcp_json: Path) -> str:
    rel = mcp_json.relative_to(REPO_ROOT)
    return rel.parts[-2]


def _allowed_hosts(texto: str) -> list[str]:
    """Extrae los hosts de cada clave allowed_hosts sin depender de PyYAML."""
    hosts: list[str] = []
    lineas = texto.splitlines()
    for i, linea in enumerate(lineas):
        m = re.match(r"^(\s*)allowed_hosts:\s*(.*)$", linea)
        if not m:
            continue
        indent, resto = len(m.group(1)), m.group(2).split(" #")[0].strip()
        if resto.startswith("["):
            hosts += [h.strip().strip("\"'") for h in resto.strip("[]").split(",") if h.strip()]
            continue
        for sig in lineas[i + 1:]:
            limpio = sig.strip()
            if not limpio or limpio.startswith("#"):
                continue
            if len(sig) - len(sig.lstrip()) <= indent and not limpio.startswith("-"):
                break
            if not limpio.startswith("-"):
                break
            hosts.append(limpio[1:].split(" #")[0].strip().strip("\"'"))
    return [h for h in hosts if h]


def auditar(registry_path: Path, estricto: bool) -> tuple[list[str], list[str]]:
    errores: list[str] = []
    avisos: list[str] = []
    reg = _load_object(registry_path, "registro")
    entradas = reg.get("conectores")
    if not isinstance(entradas, list):
        raise AuditError("El registro debe tener una lista 'conectores'.")

    ids: set[str] = set()
    por_manifiesto: dict[tuple[str, str], dict[str, Any]] = {}
    prefijos_incluidos: dict[str, dict[str, Any]] = {}
    externos: dict[str, dict[str, Any]] = {}
    hosts_api: set[str] = set()
    prefijos_planeados: dict[str, dict[str, Any]] = {}

    for e in entradas:
        cid = e.get("id")
        if not cid or cid in ids:
            errores.append(f"Registro: id vacío o duplicado: {cid!r}")
            continue
        ids.add(cid)
        tipo, estado = e.get("tipo"), e.get("estado")
        if tipo not in TIPOS:
            errores.append(f"Registro {cid}: tipo inválido {tipo!r}")
        if estado not in ESTADOS:
            errores.append(f"Registro {cid}: estado inválido {estado!r}")
        if estado == "roto":
            avisos.append(f"{cid}: estado 'roto' — {e.get('resultado_sonda') or e.get('notas')}")
        if tipo in {"mcp_http", "mcp_stdio"}:
            decl = e.get("declarado_en")
            srv = e.get("nombre_servidor")
            por_manifiesto[(decl, srv)] = e
            plugin = decl.split("/")[-2] if decl else ""
            esperado = f"mcp__plugin_{_sanitize(plugin)}_{_sanitize(srv)}__"
            if e.get("nombre_herramienta_prefijo") != esperado:
                errores.append(
                    f"Registro {cid}: prefijo {e.get('nombre_herramienta_prefijo')!r}, esperado {esperado!r}"
                )
            prefijos_incluidos[esperado] = e
        elif tipo in {"externo_opcional", "fantasma"}:
            externos[e.get("nombre_servidor")] = e
        elif tipo == "planeado":
            # Aún no existe: no puede autorizarse en tools: ni declararse en .mcp.json.
            if e.get("nombre_herramienta_prefijo"):
                prefijos_planeados[e["nombre_herramienta_prefijo"]] = e
        elif tipo == "api_directa":
            if e.get("host"):
                hosts_api.add(e["host"])

    # 1. Manifiestos .mcp.json <-> registro
    vistos: set[tuple[str, str]] = set()
    for mcp_json in sorted(REPO_ROOT.glob("**/.mcp.json")):
        if "node_modules" in mcp_json.parts or mcp_json.relative_to(REPO_ROOT).parts[0] == "docs":
            continue
        decl = str(mcp_json.relative_to(REPO_ROOT))
        servers = _load_object(mcp_json, decl).get("mcpServers", {}) or {}
        for srv, conf in servers.items():
            vistos.add((decl, srv))
            e = por_manifiesto.get((decl, srv))
            if e is None:
                errores.append(f"{decl}: servidor '{srv}' no está en el registro")
                continue
            real = conf.get("url") or " ".join([conf.get("command", "")] + conf.get("args", []))
            if e.get("url_o_comando") != real:
                errores.append(f"{decl}: '{srv}' apunta a {real!r}; el registro dice {e.get('url_o_comando')!r}")
    for key, e in por_manifiesto.items():
        if key not in vistos:
            errores.append(f"Registro {e['id']}: no existe '{key[1]}' en {key[0]}")

    # 2 y 3. Referencias mcp__ en plugins -mexico
    for md in sorted(REPO_ROOT.glob("*-mexico/**/*.md")):
        texto = md.read_text(encoding="utf-8", errors="replace")
        rel = md.relative_to(REPO_ROOT)
        en_tools = set()
        m = re.search(r"^tools:\s*\[(.*?)\]", texto, re.M)
        if m and "/agents/" in str(rel):
            en_tools = set(re.findall(r'"([^"]+)"', m.group(1)))
        for ref in sorted(set(MCP_REF_RE.findall(texto))):
            if ref.startswith("mcp__*") or re.match(r"mcp__[^_]*\*", ref):
                errores.append(f"{rel}: comodín a mitad de nombre no documentado: {ref}")
                continue
            if ref.startswith("mcp__plugin_"):
                if any(ref.startswith(p) for p in prefijos_planeados):
                    errores.append(f"{rel}: {ref} es un conector planeado que todavía no existe")
                    continue
                if not any(ref.startswith(p) for p in prefijos_incluidos):
                    errores.append(f"{rel}: {ref} no corresponde a ningún servidor incluido del registro")
                continue
            nombre = ref[len("mcp__"):].split("__", 1)[0]
            e = externos.get(nombre)
            if e is None:
                errores.append(f"{rel}: {ref} no está en el registro (¿falta el prefijo de plugin?)")
                continue
            autorizado = any(t.startswith(f"mcp__{nombre}__") for t in en_tools)
            if e["tipo"] == "fantasma" and autorizado:
                errores.append(f"{rel}: autoriza {ref}, marcado como fantasma")
            elif e["tipo"] == "externo_opcional" and autorizado:
                avisos.append(f"{rel}: autoriza el MCP externo opcional '{nombre}' (no lo incluye ningún plugin)")

    # 4. allowed_hosts de cookbooks (.yaml y .yml; lista en bloque o en línea;
    #    tolera comentarios y líneas en blanco entre elementos)
    cookbooks = REPO_ROOT / "managed-agent-cookbooks"
    for yml in sorted(list(cookbooks.glob("**/*.yaml")) + list(cookbooks.glob("**/*.yml"))):
        for host in _allowed_hosts(yml.read_text(encoding="utf-8", errors="replace")):
            if host not in hosts_api:
                errores.append(f"{yml.relative_to(REPO_ROOT)}: allowed_host '{host}' no está en el registro")

    if estricto:
        errores.extend(f"(estricto) {a}" for a in avisos)
    return errores, avisos


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--registro", type=Path, default=DEFAULT_REGISTRY)
    ap.add_argument("--estricto", action="store_true", help="tratar advertencias como errores")
    args = ap.parse_args()
    try:
        errores, avisos = auditar(args.registro, args.estricto)
    except AuditError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    for a in avisos:
        print(f"AVISO  {a}")
    for e in errores:
        print(f"ERROR  {e}")
    print(f"\n{len(errores)} errores, {len(avisos)} avisos")
    return 1 if errores else 0


if __name__ == "__main__":
    sys.exit(main())
