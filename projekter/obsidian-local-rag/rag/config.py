"""Indlæser og kontrollerer indstillingerne i .env."""

import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

PROJECT_DIR = Path(__file__).resolve().parent.parent


class ConfigError(Exception):
    pass


@dataclass
class Config:
    vault: Path
    data_dir: Path
    exclude_dirs: set
    ollama_url: str
    embed_model: str
    allow_writes: bool
    write_subdir: str

    @property
    def chroma_dir(self) -> Path:
        return self.data_dir / "chroma"

    @property
    def manifest_path(self) -> Path:
        return self.data_dir / "manifest.json"

    @property
    def backup_dir(self) -> Path:
        return self.data_dir / "backups"


def _is_inside(child: Path, parent: Path) -> bool:
    try:
        child.relative_to(parent)
        return True
    except ValueError:
        return False


def load_config() -> Config:
    env_file = PROJECT_DIR / ".env"
    if not env_file.exists():
        raise ConfigError(".env not found. Run scripts/Install.ps1 first, or copy .env.example to .env")
    load_dotenv(env_file, override=True, encoding="utf-8")

    vault_raw = os.getenv("VAULT_PATH", "").strip().strip('"')
    data_raw = os.getenv("DATA_DIR", "").strip().strip('"')
    if not vault_raw or not Path(vault_raw).expanduser().is_dir():
        raise ConfigError(f"VAULT_PATH must be an existing directory (got: {vault_raw or 'empty'})")
    if not data_raw:
        raise ConfigError("DATA_DIR must be set")

    vault = Path(vault_raw).expanduser().resolve()
    data_dir = Path(data_raw).expanduser().resolve()
    if _is_inside(data_dir, vault):
        raise ConfigError("DATA_DIR must be outside the vault")

    exclude = {d.strip().lower() for d in os.getenv("EXCLUDE_DIRS", "Templates,Private").split(",") if d.strip()}
    cfg = Config(
        vault=vault,
        data_dir=data_dir,
        exclude_dirs=exclude,
        ollama_url=os.getenv("OLLAMA_URL", "http://localhost:11434").rstrip("/"),
        embed_model=os.getenv("EMBED_MODEL", "nomic-embed-text").strip(),
        allow_writes=os.getenv("ALLOW_WRITES", "false").strip().lower() in ("1", "true", "yes", "ja"),
        write_subdir=os.getenv("WRITE_SUBDIR", "AI Inbox").strip().strip("/\\") or "AI Inbox",
    )
    cfg.data_dir.mkdir(parents=True, exist_ok=True)
    return cfg
