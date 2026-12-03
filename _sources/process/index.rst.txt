:navigation: header
:order: 15
:nav_title: Process

================================================
Gathering, Plate Capture & Parametric Process
================================================

.. rubric:: Shared Cross-Org Orders Protocol v1.0 Applied to Workshop Manuals & Engineering Standards

``phi-WORKS/orders`` runs the exact **6-stage Orders Protocol v1.0** shared across all five phi ARCHITECT organizations:

1. **Shelf Curation (`resources/shelf.json`)**: Record primary treatises, ISO/NIST standards, rights status, verified archival URLs (Internet Archive, Gallica BnF, NIST), targeted workshop plates, and parametric goals.
2. **Verified Archival Mirroring (`harvester.py`)**: Mirror public-domain manuals (Moxon, Roubo, Diderot, Nicholson, Whitworth, *Machinery's Handbook* 1914, Reuleaux, Brown 507) into git-ignored ``resources/mirror/<slug>/`` with SHA-256 provenance in ``resources/provenance.json``.
3. **Folio Ingestion (`publish folio-ingest`)**: Render 300-DPI lossless ``<NNNN>.png`` scans and map every plate, bevel diagram, and table in ``structure_map.json``.
4. **Vision Transcription & Plate Capture (`publish folio`)**: Inspect scans directly via multimodal vision (**never PDF OCR**); calibrate geometric joinery/linkage diagrams as ``.euclid-graphic`` SVGs while preserving engraving plates as inverted dark-plate rasters.
5. **Codex Compilation (`publish assemble` + `publish build`)**: Compile multi-track ``:layout: book`` editions where warranted.
6. **Exact Parametric Tables (`src/phi_works/orders/parametric.py`)**: Keep inch-to-millimeter conversions exact (``1 in = 127/5 mm``) and publish machine-readable JSON/SVG tables consumable directly by ``phi-WORKS/maker`` (FreeCAD) and ``ingetrazo``.
