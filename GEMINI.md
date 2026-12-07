# phi-WORKS • `orders` (`phi-WORKS/orders`)

Classic fabrication, joinery, dimensional tolerance, screw-thread, kinematic, and ecological habitat orders — uniting historical workshop manuals (Moxon, Roubo, Diderot *Planches*, Peter Nicholson, *Kigumi*, Reuleaux, Henry Brown *507 Movements*) and engineering/habitat orders (Renard ISO 3, Whitworth / ISO Metric Threads, ISO 286 Fits, NIST PS 20 Lumber, Yeomans Scale of Permanence, Permaculture Zones 0–5) with exact-rational tables feeding [`phi-WORKS/maker`](file:///home/phi/PROJECTS/phi-WORKS/maker/GEMINI.md), [`phi-WORKS/ingetrazo`](file:///home/phi/PROJECTS/phi-WORKS/ingetrazo/README.md), `manager`, and `propagate`.

---

## 1. Repository Identity & Shared Orders Protocol

- **Organization**: `phi-WORKS`
- **Package**: `phi_works.orders` (`src/phi_works/orders/`, Python 3.13 stdlib-only)
- **CLI**: `phi-works-orders` (`summary`, `shelf`, `thread`, `lumber`, `renard`, `fits`, `kinematics`, `habitat`, `harvest-plan`, `render-svg`, `--json`)
- **Cross-Org Peers**: Completes the 5-org **Orders Protocol v1.0** constellation alongside `phiarchitect/orders`, `photon-platform/orders`, `geometor/orders`, and `harmonic-resonance/orders`.

---

## 2. Key Modules & Paths

- `resources/shelf.json` — Master shelf of 16 craft, engineering standard, kinematic, and habitat works across 4 pillars (`craft-joinery-canons`, `standards-tolerances-fasteners`, `kinematics-bom-manufacturing`, `ecological-habitat-orders`), tracking 16 targeted plates/charts.
- `src/phi_works/orders/catalog.py` & `harvester.py` — Shared Orders Protocol v1.0 typed catalog loader and SHA-256 rights-aware archival harvester.
- `src/phi_works/orders/parametric.py` — Exact-rational (`fractions.Fraction`) **ISO 3 Renard Preferred Numbers** (`R5`, `R10`, `R20`), **ISO Metric Coarse Threads** (`M3`–`M20`), **NIST PS 20 Dressed Lumber** (exact inches & mm), **ISO 286 Hole-Basis Fits**, **Reuleaux 6 Lower Kinematic Pairs**, **Yeomans Scale of Permanence**, **Permaculture Zones 0–5**, and standalone SVG plate generator.
- `docsrc/` — Sphinx Foundation portal documenting the 16-work fabrication & habitat canon (`docsrc/canon/`), reference studies (`docsrc/studies/`), usage, and demos.

### Six-Stage Orders Protocol v1.0 (Internal Workflow)

1. **Shelf & Mirror (`resources/shelf.json`, `harvester.py`)**: Catalog treatises & ISO/NIST standards and mirror PD/open sources into git-ignored `resources/mirror/<slug>/` with SHA-256 checksums in `resources/provenance.json`.
2. **Folio Capture & Codex (`publish folio-ingest`, `publish folio`, `publish assemble`)**: Render 300-DPI `<NNNN>.png` scans, inspect via vision (never PDF OCR), calibrate geometric diagrams as `.euclid-graphic` SVGs and plates as `dark-plate` rasters.
3. **Exact Parametric Tables (`src/phi_works/orders/parametric.py`)**: Keep inch-to-mm exact (`1 in = 127/5 mm`) and emit JSON/SVG tables consumable by `phi-WORKS/maker` and `ingetrazo`.

---

## 3. Guardrails

1. **Exact Dimensional Conversions**: Always convert inches via exact `Fraction(127, 5)` (`25.4 mm`) and keep stock dimensions exact so downstream FreeCAD (`maker`) and IngeTrazo (`ingetrazo`) assemblies stay watertight (`unpaired == 0`).
2. **Rights Hygiene & Mirror Isolation**: Never commit PDFs or `resources/mirror/` downloads to git. Automated harvesting applies strictly to `public_domain` and `open_standard` works (Moxon, Roubo, Diderot, Nicholson, Whitworth, PS 20, *Machinery's Handbook* 1914, Reuleaux, Brown 507).
3. **Strict Write Boundary**: Do not modify `phi-WORKS/maker`, `phi-WORKS/ingetrazo`, `phi-WORKS/manager`, `phi-WORKS/propagate`, or `photon-platform/publish` unless explicitly requested.

---

## 4. Verification Commands (Offline Sandbox Safe)

```bash
pytest /home/phi/PROJECTS/phi-WORKS/orders/tests -c /home/phi/PROJECTS/phi-WORKS/orders/pyproject.toml
ruff check --no-cache /home/phi/PROJECTS/phi-WORKS/orders/src /home/phi/PROJECTS/phi-WORKS/orders/tests /home/phi/PROJECTS/phi-WORKS/orders/demos
publish build --repo /home/phi/PROJECTS/phi-WORKS/orders --jobs 4 --json
```
