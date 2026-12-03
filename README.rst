==================
phi-WORKS • orders
==================

**Visit the Online Archive:** `https://phi-WORKS.github.io/orders <https://phi-WORKS.github.io/orders>`_

.. image:: docsrc/_static/images/fabrication_habitat_orders.svg
   :alt: Fabrication and Habitat Orders: Renard R10, Dressed Lumber, and Permaculture Zones
   :align: center

Classic fabrication, joinery, dimensional tolerance, screw-thread, kinematic, and ecological habitat orders — pairing primary workshop plate capture (Roubo, Moxon, Diderot *Planches*, Nicholson, Reuleaux, Henry Brown) with exact-rational engineering tables feeding `phi-WORKS/maker` (FreeCAD), `phi-WORKS/ingetrazo` (BIM), `manager`, and `propagate`.

Core Capabilities
-----------------

- **Curated Fabrication & Habitat Shelf** (``resources/shelf.json``): 16 classic works and standards across *Craft & Joinery Canons*, *Preferred Numbers, Threads & Stock*, *Kinematics & BOM*, and *Ecological Habitat Orders*.
- **Exact Engineering Tables** (``phi_works.orders.parametric``): ISO 3 Renard preferred numbers (``R5/R10/R20``), ISO metric coarse threads (``M3``–``M20`` pitch, tap drill, clearance holes, hex flats), NIST PS 20 nominal-vs-actual dressed lumber in exact ``Fraction`` inches and millimeters, and ISO 286 hole-basis fits.
- **Kinematics & Habitat Permanence**: Franz Reuleaux's 6 lower kinematic pairs, P. A. Yeomans's 8-layer Keyline Scale of Permanence (aligned to Stewart Brand's 6S layers), and Mollison/Holmgren's Permaculture Zones 0–5.

Quick Start
-----------

.. code-block:: bash

   PYTHONPATH=src python3 -m phi_works.orders summary
   PYTHONPATH=src python3 -m phi_works.orders thread M8 --json
   PYTHONPATH=src python3 -m phi_works.orders lumber 2x6
   PYTHONPATH=src python3 -m phi_works.orders renard 17.3 --series R10
   PYTHONPATH=src python3 -m phi_works.orders habitat
   PYTHONPATH=src python3 demos/demo.py
