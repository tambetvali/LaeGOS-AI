# LaGOS-Smartcard

Smartcard factory built on the same catalog and Sheep Counter code as `LaGOS-MCP/Claude` (shared via `../LaGOS-Common`).
```bash
python factory.py truth_value A
python factory.py number +2 --R 2 --format md
python factory.py repo LaeLane --format html
python factory.py logo spibody --format html
python factory.py author
```
Kinds: `truth_value`, `number`, `repo`, `logo`, `author`. Formats: `json` (default), `md`, `html`.
A card is `{kind, title, summary, facts, links, image?}`. Add a kind by adding a branch in `card()`.
