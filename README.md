# Concrete Batch Takeoff CLI

> Offline companion for the [ConcreteSketch concrete slab calculator](https://concretesketch.com/concrete-slab-calculator). Project portal: [ConcreteSketch — sketch the pour, get the order](https://concretesketch.com/).

**Batch concrete takeoff for slabs, aprons, circles and cutouts with bag counts, order rounding and CSV/JSON reports.**

**Keywords:** concrete calculator, slab takeoff, construction estimating, cubic yards, bagged concrete, Python CLI

## Why this PC companion exists

ConcreteSketch calculates one interactive pour at a time. This PC companion reads many jobs and zones from CSV, preserves signed cutouts and produces an auditable batch report without a browser.

## Features

- Rectangle, flared-apron and circular zones with quantities and signed deductions
- Unrounded volume for bag counts; separate ready-mix order rounding
- US 40/50/60/80 lb nominal bag yields and placed-weight estimates
- Grouped CSV or JSON output for estimating spreadsheets and archival records

![Concrete Batch Takeoff CLI offline workflow](docs/overview.svg)

## Quick start

Requires Python 3.10+. No third-party runtime packages, account, API key or network connection is needed.

```bash
git clone https://github.com/anleeylee/concrete-batch-takeoff-cli.git
cd concrete-batch-takeoff-cli
$env:PYTHONPATH = "src"  # Windows PowerShell
python -m concrete_batch_takeoff.cli --input examples/zones.csv --output takeoff.csv --format csv --waste 10 --bag 80
python -m unittest discover -s tests -v
```

On macOS/Linux, use `export PYTHONPATH=src` instead of the PowerShell environment assignment. You can also run `pip install -e .` and use the installed `concrete-batch-takeoff-cli` command.

## Input contract

CSV columns:

```text
job_id, zone_id, shape, operation, length_ft, width_ft, end_width_ft, diameter_ft, thickness_in, quantity
```

Numeric fields use the units in their names. The example file demonstrates the complete schema. Invalid, negative or inconsistent quantities fail loudly rather than receiving invented defaults.

## Outputs and calculation boundaries

- Intermediate calculations remain unrounded until a documented purchase, vehicle or reporting boundary.
- Reference constants are separated from user-supplied prices, plant rules and vehicle ratings.
- Outputs are deterministic and suitable for reproducible estimating, testing and data analysis.

## Companion open dataset

The repository includes the same files published as **[Concrete Slab Takeoff Reference Tables](https://www.kaggle.com/datasets/leeanleey/concrete-slab-takeoff-reference)** on Kaggle:

- `data/slab_takeoff_reference.csv`
- `data/bag_yield_reference.csv`
- `data/data_dictionary.csv`

`data/data_dictionary.csv` defines every published column. `scripts/reproduce_data.py` regenerates the derived tables with the package code. Data is CC BY 4.0; code is MIT.

## Methodology and sources

- [ConcreteSketch methodology and parameter data dictionary](https://concretesketch.com/about) — calculation assumptions, rounding boundaries and provenance tiers.
- [ConcreteSketch concrete slab calculator](https://concretesketch.com/concrete-slab-calculator) — interactive browser version and worked examples.
- [QUIKRETE Concrete Mix No. 1101 data sheet](https://www.quikrete.com/pdfs/data_sheet-concrete%20mix%201101.pdf?sl_via=direct) — nominal bag yields where applicable.

## Limitations

Geometry and quantity estimating only. Overlapping deductions are subtracted independently. Confirm actual bag yield, subgrade, thickness, mix design and order with the supplier or a licensed engineer.

## Repository structure

```text
concrete-batch-takeoff-cli/
├── README.md
├── index.html
├── sitemap.xml
├── LICENSE
├── CONTRIBUTING.md
├── CHANGELOG.md
├── pyproject.toml
├── requirements.txt
├── .gitignore
├── docs/
│   └── overview.svg
├── examples/
│   └── zones.csv
├── src/concrete_batch_takeoff/
│   ├── __init__.py
│   ├── __main__.py
│   ├── core.py
│   └── cli.py
├── tests/
│   └── test_core.py
├── scripts/
│   └── reproduce_data.py
└── data/
    ├── LICENSE
    ├── slab_takeoff_reference.csv
    ├── bag_yield_reference.csv
    ├── data_dictionary.csv
```

## Citation

```text
ConcreteSketch contributors (2026). Concrete Batch Takeoff CLI (Version 1.0.0) [Computer software].
https://github.com/anleeylee/concrete-batch-takeoff-cli
Companion data: https://www.kaggle.com/datasets/leeanleey/concrete-slab-takeoff-reference
```

## Contributing and license

See [CONTRIBUTING.md](CONTRIBUTING.md) and [CHANGELOG.md](CHANGELOG.md). Code is released under the [MIT License](LICENSE); datasets under [CC BY 4.0](data/LICENSE).
