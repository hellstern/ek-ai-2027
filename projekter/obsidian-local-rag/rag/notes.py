"""Finder, læser og deler noter i tekstbidder."""

import hashlib
import re
from pathlib import Path

MAX_CHARS = 1200


def iter_notes(cfg):
    for path in sorted(cfg.vault.rglob("*.md")):
        rel = path.relative_to(cfg.vault)
        parts = [p.lower() for p in rel.parts[:-1]]
        if any(p.startswith(".") for p in rel.parts):
            continue
        if any(p in cfg.exclude_dirs for p in parts):
            continue
        yield rel.as_posix(), path


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig")


def sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def chunk(text: str):
    """Del i afsnit (adskilt af tomme linjer og overskrifter), og saml dem til
    tekstbidder på højst ca. MAX_CHARS tegn. Returnér (tekst, første linje, sidste linje)."""
    paras, cur, start = [], [], 0
    for i, line in enumerate(text.splitlines(), 1):
        heading = bool(re.match(r"#{1,6}\s", line))
        if not line.strip() or heading:
            if cur:
                paras.append(("\n".join(cur), start, i - 1))
                cur = []
            if not line.strip():
                continue
        if not cur:
            start = i
        cur.append(line)
    if cur:
        paras.append(("\n".join(cur), start, start + len(cur) - 1))

    chunks, buf, b_start, b_end = [], [], None, None
    for t, s, e in paras:
        new_section = t.startswith("#")
        if buf and (sum(len(x) for x in buf) + len(t) > MAX_CHARS or (new_section and sum(len(x) for x in buf) > MAX_CHARS // 3)):
            chunks.append(("\n\n".join(buf), b_start, b_end))
            buf, b_start = [], None
        if len(t) > MAX_CHARS * 2:
            for k in range(0, len(t), MAX_CHARS):
                chunks.append((t[k:k + MAX_CHARS], s, e))
            continue
        buf.append(t)
        b_start = b_start or s
        b_end = e
    if buf:
        chunks.append(("\n\n".join(buf), b_start, b_end))
    return chunks


def safe_path(cfg, rel: str) -> Path:
    """Sti inde i vaulten. Afviser forsøg på at gå uden for den."""
    rel = rel.replace("\\", "/").lstrip("/")
    p = (cfg.vault / rel).resolve()
    try:
        p.relative_to(cfg.vault)
    except ValueError:
        raise ValueError("Path is outside the vault") from None
    return p
