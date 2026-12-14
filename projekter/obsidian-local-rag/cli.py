"""Kommandolinje til kontrol og indeksering. Bruges af scripts/Verify.ps1 og scripts/Index.ps1."""

import asyncio
import json
import sys

from rag import embed, index
from rag.config import ConfigError, load_config


def verify():
    out = {}
    try:
        cfg = load_config()
    except ConfigError as e:
        print(json.dumps({"config": "error", "message": str(e)}, ensure_ascii=False, indent=1))
        return 1
    out.update({"config": "ok", "vault": str(cfg.vault), "data_dir": str(cfg.data_dir)})
    try:
        out["dimensions"] = embed.check(cfg)
        out["ollama"] = "ok"
    except embed.OllamaError as e:
        out["ollama"] = "error"
        out["message"] = str(e)
    try:
        import server
        tools = asyncio.run(server.mcp.list_tools())
        out["tools"] = [t.name for t in tools]
    except Exception as e:
        out["tools"] = f"error: {e}"
    out.update(index.status(cfg))
    print(json.dumps(out, ensure_ascii=False, indent=1))
    return 0 if out.get("ollama") == "ok" and isinstance(out.get("tools"), list) else 1


def run_index():
    try:
        cfg = load_config()
        print(json.dumps(index.refresh(cfg), ensure_ascii=False))
        return 0
    except (ConfigError, embed.OllamaError) as e:
        print(f"Fejl: {e}")
        return 1


def _claude_config_path():
    import os
    import platform
    from pathlib import Path
    home = Path.home()
    if platform.system() == "Windows":
        appdata = Path(os.environ.get("APPDATA", home / "AppData/Roaming"))
        local = Path(os.environ.get("LOCALAPPDATA", home / "AppData/Local"))
        # Claude installeret fra Microsoft Store gemmer konfigurationen et andet sted.
        for pkg in sorted((local / "Packages").glob("Claude_*")) if (local / "Packages").exists() else []:
            store = pkg / "LocalCache/Roaming/Claude"
            if store.exists():
                return store / "claude_desktop_config.json"
        return appdata / "Claude/claude_desktop_config.json"
    if platform.system() == "Darwin":
        return home / "Library/Application Support/Claude/claude_desktop_config.json"
    return home / ".config/Claude/claude_desktop_config.json"


def configure(apply=False):
    import datetime as dt
    import shutil
    from pathlib import Path
    from rag.config import PROJECT_DIR
    py = Path(sys.executable)
    entry = {"command": str(py), "args": [str(PROJECT_DIR / "server.py")]}
    generated = PROJECT_DIR / "claude_desktop_config.generated.json"
    generated.write_text(json.dumps({"mcpServers": {"obsidian-notes": entry}}, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Lavet: {generated}")
    if not apply:
        print("Kontrollér filen, og kør derefter med -Apply (Windows) eller --apply (Mac) for at tilføje forbindelsen.")
        return 0
    target = _claude_config_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    data = {}
    if target.exists():
        raw = target.read_text(encoding="utf-8-sig").strip()
        if raw:
            try:
                data = json.loads(raw)
            except json.JSONDecodeError:
                print(f"Fejl: {target} er ikke gyldig JSON. Ret eller flyt filen, og prøv igen.")
                return 1
        backup = target.with_name(f"claude_desktop_config.backup-{dt.datetime.now():%Y%m%d-%H%M%S}.json")
        shutil.copy2(target, backup)
        print(f"Sikkerhedskopi: {backup}")
    data.setdefault("mcpServers", {})["obsidian-notes"] = entry
    target.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Forbindelsen er tilføjet i: {target}")
    print("Luk Claude Desktop helt, og åbn det igen.")
    return 0


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "verify":
        sys.exit(verify())
    if cmd == "index":
        sys.exit(run_index())
    if cmd == "configure":
        sys.exit(configure(apply="--apply" in sys.argv))
    print("Brug: cli.py verify | index | configure [--apply]")
    sys.exit(2)
