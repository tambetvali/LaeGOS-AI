# SheepCounter (LaeGOS-AI)

Working notes for the Laegna Sheep Counters (source: `tambetvali/Laegna-Sheep-Counters`).
- Python generator: `../LaGOS-Common/laegna_common/sheep.py` (port of `SheepCounter1/sheepcounter.js`).
- Pages: the MCP tool `sheep_html` returns the counter as one HTML file or as HTML + CSS + JS.
- Manual: `MANUAL.md`.
- All of it is **Ord** (ordinary numbers, R=1..4).
```python
from laegna_common import sheep
sheep.generate(2)                 # 68 numbers on the frequential ring R=2
sheep.convert("IA", R=2)          # {'laegna': 'IA', 'signed': -6, 'unsigned': 3, ...}
sheep.convert("u3", R=2)          # unsigned lookup
sheep.generate(3, "octavian")     # 20 numbers (OA digits)
```
