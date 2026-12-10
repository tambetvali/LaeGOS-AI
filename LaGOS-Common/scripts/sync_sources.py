"""Pre-download the large upstream data files into the cache (or a data dir).

  python sync_sources.py                 # all files into LAEGNA_CACHE_DIR
  python sync_sources.py --tiers mini    # only gosdb-mini
Lanes and gosdb are fetched in full; the server filters R to 1..4 when serving.
"""
import argparse, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from laegna_common import datastore

ap = argparse.ArgumentParser(); ap.add_argument("--tiers", nargs="*", default=["gosdb", "gosdb-small", "gosdb-mini"])
a = ap.parse_args()
for name in datastore.UPSTREAM:
    if "/" in name and name.split("/")[0] not in a.tiers:
        continue
    try:
        print("ok  ", datastore.path_for(name), flush=True)
    except Exception as e:
        print("FAIL", name, e, file=sys.stderr)
