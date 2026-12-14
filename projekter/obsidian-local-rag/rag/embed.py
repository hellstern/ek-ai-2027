"""Embeddings via Ollama's lokale API (ingen ekstra pakker)."""

import json
import urllib.error
import urllib.request


class OllamaError(Exception):
    pass


def embed(cfg, texts, kind="document"):
    """Returnér en vektor pr. tekst. nomic-embed-text vil have et præfiks."""
    prefix = ""
    if "nomic" in cfg.embed_model:
        prefix = "search_query: " if kind == "query" else "search_document: "
    body = json.dumps({"model": cfg.embed_model, "input": [prefix + t for t in texts]}).encode("utf-8")
    req = urllib.request.Request(f"{cfg.ollama_url}/api/embed", data=body,
                                 headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            data = json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", "replace")
        if e.code == 404 or "not found" in detail:
            raise OllamaError(f"Model '{cfg.embed_model}' not found. Run: ollama pull {cfg.embed_model}") from None
        raise OllamaError(f"Ollama error {e.code}: {detail}") from None
    except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
        raise OllamaError(f"Ollama is not responding at {cfg.ollama_url}. Start Ollama and try again ({e})") from None
    vecs = data.get("embeddings")
    if not vecs or len(vecs) != len(texts):
        raise OllamaError("Ollama returned no embeddings")
    return vecs


def check(cfg):
    vec = embed(cfg, ["test"])[0]
    return len(vec)
