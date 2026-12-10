"""Curated catalogs (sites, words, truth values, author, repos, logos, urls)."""
from .datastore import load_json


def collection(name):
    return load_json(f"collections/{name}.json")


def get(name):
    return load_json(f"{name}.json")


def recognize(words):
    """Score a list of words against the Laegna recognition list."""
    wl = get("wordlist")
    have = {w.lower() for w in words}
    hits = sorted(have & {k.lower() for k in wl["words"]})
    return {"hits": hits, "score": len(hits), "is_laegna": len(hits) >= wl["threshold"]}
