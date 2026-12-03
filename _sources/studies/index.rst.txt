:navigation: header
:order: 25
:nav_title: Studies

=============================================
Engineering, Tolerance & Habitat Studies
=============================================

.. rubric:: ISO Metric Threads, NIST PS 20 Lumber, Renard Numbers & Yeomans Permanence

ISO Metric Coarse Thread Reference (`M3`–`M16`)
-----------------------------------------------

:data:`phi_works.orders.ISO_METRIC_THREADS` provides exact millimeter dimensions consumable directly by FreeCAD scripts in ``phi-WORKS/maker``:

.. list-table::
   :header-rows: 1
   :widths: 14 14 14 16 18 12 12

   * - Size
     - Major (mm)
     - Pitch (mm)
     - Tap Drill (mm)
     - Close Clear (mm)
     - Med Clear
     - Hex Flats
   * - ``M3``
     - 3.0
     - 0.50
     - 2.5
     - 3.2
     - 3.4
     - 5.5
   * - ``M4``
     - 4.0
     - 0.70
     - 3.3
     - 4.3
     - 4.5
     - 7.0
   * - ``M5``
     - 5.0
     - 0.80
     - 4.2
     - 5.3
     - 5.5
     - 8.0
   * - ``M6``
     - 6.0
     - 1.00
     - 5.0
     - 6.4
     - 6.6
     - 10.0
   * - ``M8``
     - 8.0
     - 1.25
     - 6.8
     - 8.4
     - 9.0
     - 13.0
   * - ``M10``
     - 10.0
     - 1.50
     - 8.5
     - 10.5
     - 11.0
     - 16.0
   * - ``M12``
     - 12.0
     - 1.75
     - 10.2
     - 13.0
     - 13.5
     - 18.0
   * - ``M16``
     - 16.0
     - 2.00
     - 14.0
     - 17.0
     - 17.5
     - 24.0

.. figure:: ../_static/images/fabrication_habitat_orders.svg
   :alt: Fabrication and Habitat Orders SVG Plate
   :align: center

   Standalone SVG generated via ``phi-works-orders render-svg``.

Yeomans Scale of Permanence & Brand 6S Alignment
------------------------------------------------

:data:`phi_works.orders.HABITAT_SCALE_OF_PERMANENCE` connects landscape stewardship directly to architectural shearing layers in ``phiarchitect/orders`` and ``holonica``:

.. list-table::
   :header-rows: 1
   :widths: 8 20 18 18 36

   * - Rank
     - Keyline Layer
     - Timescale
     - Brand 6S / Holonica
     - Stewardship Principle
   * - 1
     - Climate
     - Centuries–Millennia
     - Site
     - Design with sun, wind, frost, and rainfall regimes.
   * - 2
     - Landform
     - Geologic
     - Site
     - Read ridges, valleys, and keypoint inflections.
   * - 3
     - Water
     - Generations
     - Site / Vessels
     - Slow, spread, sink, and store gravity-fed water on contour.
   * - 4
     - Access / Roads
     - Decades–Centuries
     - Site
     - Route circulation along dry ridges and contours.
   * - 5
     - Trees & Forests
     - Decades
     - Skin / Lungs
     - Anchor windbreaks, microclimate canopy, and timber supply.
   * - 6
     - Buildings
     - 50–200 Years
     - Structure / Skin
     - Site architecture in service to water, sun, and access.
   * - 7
     - Subdivisions
     - Years–Decades
     - Space Plan
     - Place adaptable fences, paddocks, and garden beds.
   * - 8
     - Soil
     - Seasonal–Annual
     - Stuff / Metabolism
     - Regenerate living humus fastest of all layers.
