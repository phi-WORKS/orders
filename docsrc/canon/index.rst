:navigation: header
:order: 20
:nav_title: Canon

=====================================
Fabrication & Habitat Seed Canon
=====================================

.. rubric:: 16 Classic Workshop Manuals, Engineering Standards & Habitat Orders (16 Targeted Plates)

The authoritative catalog lives in ``resources/shelf.json`` and is queryable via ``phi-works-orders shelf --json``.

.. list-table::
   :header-rows: 1
   :widths: 18 32 14 10 26

   * - Pillar
     - Classic Works & Standards
     - Rights
     - Stage
     - Key Plates & Parametric Outputs
   * - **Craft & Joinery**
     - **Moxon** (1677), **Roubo** (*L'Art du Menuisier*, 1769 — Pilot #1), **Diderot *Planches***, **Nicholson** (1792), **Seike** (*Kigumi*)
     - 4 PD / 1 Ref
     - ``stage_1``
     - Mortise/tenon ratios, dovetail & stair geometry, compound bevels, interlocking FreeCAD joints.
   * - **Tolerances & Fasteners**
     - **Renard ISO 3**, **Whitworth / ISO Metric Threads**, **ISO 286 Fits**, **NIST PS 20 Lumber**, ***Machinery's Handbook* (1914)**
     - PD / Open
     - ``stage_5``
     - R5/R10/R20 series, M3–M20 tap/clearance drills, exact dressed lumber, H7 hole-basis fits.
   * - **Kinematics & BOM**
     - **Franz Reuleaux** (1875), **Henry T. Brown** (*507 Mechanical Movements*, 1868 — Pilot #2), **ISO 10303 STEP / BOM**
     - PD / Open
     - ``stage_5``
     - 6 lower kinematic pairs (DOF), linkage pattern index, CAD-to-BOM cut-list hierarchy.
   * - **Ecological Habitat**
     - **P. A. Yeomans** (*Scale of Permanence*, 1954), **Mollison & Holmgren** (*Permaculture Zones 0–5*), **Botanical Propagation Taxonomy**
     - Reference
     - ``stage_5``
     - 8-layer landscape permanence ↔ Brand 6S ↔ Zones 0–5 ↔ ``manager`` & ``propagate`` workflows.
