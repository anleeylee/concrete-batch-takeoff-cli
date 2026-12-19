# Concrete Slab Takeoff Reference Tables

> Citation-ready open data companion to the [ConcreteSketch concrete slab calculator](https://concretesketch.com/concrete-slab-calculator). Maintained with links to [ConcreteSketch](https://concretesketch.com/).

## Overview

Derived tables use raw slab volume = length × width × thickness, add 10% waste, count bags from the unrounded waste-adjusted volume and round the ready-mix order separately to 0.25 yd³. The 30-row slab reference covers ten plan sizes at 4, 5 and 6 inches. Bag yields are manufacturer-nominal values, not guaranteed field yield.

## Files

- `slab_takeoff_reference.csv` — 30 data rows.
- `bag_yield_reference.csv` — 5 data rows.
- `data_dictionary.csv` — field names, inferred data types and definitions for every file.
- `datapackage.json` — machine-readable resource manifest.
- `dataset-metadata.json` — Kaggle publication metadata.

## Data provenance and scope

- **Source-listed rows** retain publisher, URL, verification status and applicability notes.
- **Derived rows** are deterministic calculations from the documented formulas, not field measurements.
- **Synthetic scenarios** test algorithms under explicit inputs; they are not presented as supplier prices, legal vehicle ratings or universal plant policies.
- Empty or unknown values are not imputed. Check `record_type`, `verification_status`, `scope` and source URLs before reuse.

## Sources and methodology

- [ConcreteSketch methodology](https://concretesketch.com/about)
- [QUIKRETE No. 1101 data sheet](https://www.quikrete.com/pdfs/data_sheet-concrete%20mix%201101.pdf?sl_via=direct)

## Reuse and citation

CSV files use UTF-8 encoding and comma delimiters. Numeric values retain enough precision to reproduce the published results; display rounding alone does not define purchase rounding.

```text
ConcreteSketch contributors (2026). Concrete Slab Takeoff Reference Tables (Version 1.0.0) [Data set].
https://www.kaggle.com/datasets/leeanleey/concrete-slab-takeoff-reference
Project portal: https://concretesketch.com/
```

License: **Creative Commons Attribution 4.0 International (CC BY 4.0)**. Attribute ConcreteSketch, link to the license and indicate changes. Code that regenerates derived tables is available in the matching GitHub repository and is MIT licensed.

## Version

- 1.0.0 — initial public release, 2026-12-19.
