"""Søgeindeks i ChromaDB. Opdaterer kun nye og ændrede noter."""

import json
import logging

from . import embed as emb
from . import notes

COLLECTION = "notes"
BATCH = 32
log = logging.getLogger("obsidian-local-rag")


def _client(cfg):
    import chromadb
    from chromadb.config import Settings
    return chromadb.PersistentClient(path=str(cfg.chroma_dir), settings=Settings(anonymized_telemetry=False))


def _collection(cfg):
    return _client(cfg).get_or_create_collection(COLLECTION, metadata={"hnsw:space": "cosine"})


def _load_manifest(cfg):
    if cfg.manifest_path.exists():
        m = json.loads(cfg.manifest_path.read_text(encoding="utf-8"))
        if m.get("vault") == str(cfg.vault) and m.get("model") == cfg.embed_model:
            return m
    return {"vault": str(cfg.vault), "model": cfg.embed_model, "files": {}}


def _save_manifest(cfg, m):
    cfg.manifest_path.write_text(json.dumps(m, ensure_ascii=False, indent=1), encoding="utf-8")


def refresh(cfg):
    col = _collection(cfg)
    manifest = _load_manifest(cfg)
    known = manifest["files"]
    if not known and col.count():
        # Vault eller model er skiftet: start forfra.
        _client(cfg).delete_collection(COLLECTION)
        col = _collection(cfg)

    result = {"updated": 0, "unchanged": 0, "deleted": 0, "errors": []}
    seen = set()
    for rel, path in notes.iter_notes(cfg):
        seen.add(rel)
        try:
            text = notes.read_text(path)
        except Exception as e:
            result["errors"].append(f"{rel}: {e}")
            continue
        h = notes.sha256(text)
        if known.get(rel, {}).get("sha256") == h:
            result["unchanged"] += 1
            continue
        try:
            pieces = notes.chunk(text)
            col.delete(where={"path": rel})
            for i in range(0, len(pieces), BATCH):
                batch = pieces[i:i + BATCH]
                vecs = emb.embed(cfg, [f"{rel}\n{t}" for t, _, _ in batch])
                col.add(
                    ids=[f"{rel}#{i + j}" for j in range(len(batch))],
                    embeddings=vecs,
                    documents=[t for t, _, _ in batch],
                    metadatas=[{"path": rel, "start_line": s, "end_line": e} for _, s, e in batch],
                )
            known[rel] = {"sha256": h, "chunks": len(pieces)}
            result["updated"] += 1
        except emb.OllamaError:
            _save_manifest(cfg, manifest)
            raise
        except Exception as e:
            result["errors"].append(f"{rel}: {e}")
    for rel in list(known):
        if rel not in seen:
            col.delete(where={"path": rel})
            del known[rel]
            result["deleted"] += 1
    _save_manifest(cfg, manifest)
    result["chunks"] = col.count()
    return result


def status(cfg):
    m = _load_manifest(cfg)
    try:
        chunks = _collection(cfg).count()
    except Exception:
        chunks = 0
    return {"vault": str(cfg.vault), "notes_indexed": len(m["files"]), "chunks": chunks,
            "embed_model": cfg.embed_model, "allow_writes": cfg.allow_writes}


def search(cfg, query, limit=5):
    col = _collection(cfg)
    if col.count() == 0:
        return []
    vec = emb.embed(cfg, [query], kind="query")[0]
    res = col.query(query_embeddings=[vec], n_results=min(limit, col.count()))
    out = []
    for doc, meta, dist in zip(res["documents"][0], res["metadatas"][0], res["distances"][0]):
        out.append({"path": meta["path"], "lines": f"{meta['start_line']}-{meta['end_line']}",
                    "score": round(1 - dist, 3), "text": doc})
    return out
