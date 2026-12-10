"""Trivia from LaeGOS-Alpha: JSON blocks embedded in md files (physics, math,
constants, scopes, lanes...). Extracted on demand with a docstring taken from
the file and the nearest heading above the block."""
import json, re
from .datastore import fetch

REPO = "LaeGOS-Alpha"
FILES = [
    "LaeGOS-Skydrive/DataCore/DecoderReference.md", "LaeGOS-Skydrive/DataCore/DataFiles.md",
    "LaeGOS-Skydrive/DataCore/Lanes.md", "LaeGOS-Skydrive/DataCore/NumberDatabase.md",
    "LaeGOS-Skydrive/DataCore/LaneDatabase.md", "LaeGOS-Skydrive/DataCore/ExtensionsReference.md",
    "LaeGOS-Skydrive/DataCore/NumberSpace.md", "LaeGOS-Skydrive/DataCore/discrete_base4.md",
    "LaeGOS-Skydrive/64G.md", "LaeGOS-Skydrive/DataRfx/laegna.md", "LaeGOS-Skydrive/DataLib/64f.md",
    "LaeGOS-Skydrive/DataLib/numberDecoder.md", "LaeGOS-Skydrive/DataLib/64g_tables.md",
    "LaeGOS-Skydrive/DataServer/README.md", "RanksAndClasses/SextantumTableChatGPT.md",
    "Metronomics/LaColoricsTradition.md", "Metronomics/LaZeroCurve.md", "Metronomics/LaeEatynomics.md",
]
BLOCK = re.compile(r"```json\s*\n(.*?)```", re.S)


def extract(path):
    text = fetch(REPO, path)
    out = []
    for i, m in enumerate(BLOCK.finditer(text)):
        try:
            data = json.loads(m.group(1))
        except ValueError:
            continue  # skip non-strict JSON snippets
        heads = re.findall(r"(?m)^#+\s+(.*)$", text[:m.start()])
        out.append({"id": f"{path}#{i}", "source": f"https://github.com/tambetvali/{REPO}/blob/main/{path}",
                    "docstring": f"JSON block {i} in {path.split('/')[-1]}" + (f", under '{heads[-1]}'" if heads else ""),
                    "data": data})
    return out


def index():
    res = []
    for f in FILES:
        try:
            for b in extract(f):
                res.append({k: b[k] for k in ("id", "docstring", "source")})
        except Exception as e:  # network/file problems must not break the index
            res.append({"id": f, "error": str(e)})
    return res


def get(block_id):
    path = block_id.split("#")[0]
    return next(b for b in extract(path) if b["id"] == block_id)
