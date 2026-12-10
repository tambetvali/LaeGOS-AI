"""Lanes (gosdb / LaeLane). Only R = 1, 2, 3, 4 are served: R = 0.5 is not
standardized and is deliberately dropped."""
from .datastore import load_json
TIERS = {"full": "gosdb", "small": "gosdb-small", "mini": "gosdb-mini"}
ALLOWED_R = ("1", "2", "3", "4")


def load_lanes(tier="mini", unflip=False, r=None):
    if tier not in TIERS:
        raise ValueError(f"tier must be one of {list(TIERS)}")
    d = load_json(f"{TIERS[tier]}/lanes{'_unflip' if unflip else ''}.json")
    keep = [str(r)] if r is not None else list(ALLOWED_R)
    if any(k not in ALLOWED_R for k in keep):
        raise ValueError("R must be 1, 2, 3 or 4")
    return {"format": d["format"], "axes": d["axes"], "tier": tier,
            "unflip": unflip, "R": {k: v for k, v in d["R"].items() if k in keep}}
