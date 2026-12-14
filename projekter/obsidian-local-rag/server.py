"""MCP-server, der giver Claude adgang til dine Obsidian-noter.

Claude Desktop starter serveren selv. Du skal ikke køre den manuelt.
"""

import datetime as dt
import logging
import shutil
import sys

from mcp.server.fastmcp import FastMCP

from rag import index, notes
from rag.config import load_config

logging.basicConfig(stream=sys.stderr, level=logging.INFO)
cfg = load_config()
mcp = FastMCP("obsidian-notes")


@mcp.tool()
def search_notes(query: str, limit: int = 5) -> list:
    """Søg i brugerens Obsidian-noter efter betydning. Returnerer tekstbidder med filnavn og linjenumre,
    som skal angives som kilde i svaret. Kør refresh_index, hvis nye noter mangler."""
    return index.search(cfg, query, max(1, min(limit, 20)))


@mcp.tool()
def read_note(path: str) -> dict:
    """Læs en hel note. path er relativ til vaulten, fx 'Kursus/Gang 3.md'.
    Returnerer indhold med linjenumre og en kontrolværdi (sha256), som write_note kræver ved ændringer."""
    p = notes.safe_path(cfg, path)
    if not p.is_file():
        raise ValueError(f"Note not found: {path}. Use list_notes to see the notes.")
    text = notes.read_text(p)
    numbered = "\n".join(f"{i:4d}  {l}" for i, l in enumerate(text.splitlines(), 1))
    return {"path": path, "sha256": notes.sha256(text), "content": numbered}


@mcp.tool()
def list_notes(folder: str = "") -> list:
    """Vis filnavnene på de noter, løsningen må læse. folder kan begrænse til en undermappe."""
    prefix = folder.replace("\\", "/").strip("/")
    return [rel for rel, _ in notes.iter_notes(cfg) if not prefix or rel.startswith(prefix + "/")]


@mcp.tool()
def index_status() -> dict:
    """Vis vault, antal indekserede noter og tekstbidder, og om skriveadgang er slået til."""
    return index.status(cfg)


@mcp.tool()
def refresh_index() -> dict:
    """Opdatér søgeindekset med nye, ændrede og slettede noter."""
    return index.refresh(cfg)


if cfg.allow_writes:

    @mcp.tool()
    def write_note(path: str, content: str, expected_sha256: str = "") -> dict:
        """Gem en note i skrivemappen (WRITE_SUBDIR). Vis altid brugeren teksten og få et ja, før du gemmer.
        Findes noten i forvejen, skal expected_sha256 være kontrolværdien fra read_note."""
        rel = path.replace("\\", "/").lstrip("/")
        if not rel.lower().endswith(".md"):
            rel += ".md"
        sub = cfg.write_subdir.replace("\\", "/")
        if not (rel == sub or rel.startswith(sub + "/")):
            rel = f"{sub}/{rel}"
        p = notes.safe_path(cfg, rel)
        write_root = notes.safe_path(cfg, sub)
        try:
            p.relative_to(write_root)
        except ValueError:
            raise ValueError(f"Writes are only allowed in '{sub}'") from None
        if p.exists():
            current = notes.sha256(notes.read_text(p))
            if expected_sha256 != current:
                raise ValueError("Conflict: the note has changed or expected_sha256 is missing. Read it again with read_note.")
            stamp = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
            backup = cfg.backup_dir / f"{rel}.{stamp}.bak"
            backup.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(p, backup)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content, encoding="utf-8")
        return {"saved": rel, "sha256": notes.sha256(content), "note": "Run refresh_index to make it searchable."}


if __name__ == "__main__":
    mcp.run()
