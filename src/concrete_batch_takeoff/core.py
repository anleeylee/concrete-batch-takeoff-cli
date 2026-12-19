"""Offline batch concrete quantity takeoff."""
import csv
import json
import math
from collections import defaultdict

FT3_PER_YD3 = 27.0
M3_PER_YD3 = 0.764554857984
BAG_YIELDS_FT3 = {40: 0.30, 50: 0.375, 60: 0.45, 80: 0.60}


def ceil_increment(value, increment):
    if value < 0 or increment <= 0:
        raise ValueError("value must be nonnegative and increment positive")
    return math.ceil((value - 1e-12) / increment) * increment


def zone_volume_ft3(row):
    shape = row["shape"].strip().lower()
    operation = row.get("operation", "add").strip().lower() or "add"
    if operation not in {"add", "subtract"}:
        raise ValueError("operation must be add or subtract")
    thickness = float(row["thickness_in"])
    quantity = float(row.get("quantity") or 1)
    if thickness <= 0 or quantity <= 0:
        raise ValueError("thickness and quantity must be positive")
    if shape == "rectangle":
        area = float(row["length_ft"]) * float(row["width_ft"])
    elif shape == "apron":
        area = float(row["length_ft"]) * (float(row["width_ft"]) + float(row["end_width_ft"])) / 2
    elif shape == "circle":
        area = math.pi * (float(row["diameter_ft"]) / 2) ** 2
    else:
        raise ValueError("shape must be rectangle, apron or circle")
    if area <= 0:
        raise ValueError("zone area must be positive")
    sign = -1 if operation == "subtract" else 1
    return sign * area * (thickness / 12.0) * quantity


def estimate_job(rows, waste_pct=10.0, bag_lb=80, order_increment_yd3=0.25, density_lb_ft3=150.0):
    rows = list(rows)
    if not rows:
        raise ValueError("a job needs at least one zone")
    if bag_lb not in BAG_YIELDS_FT3:
        raise ValueError("bag_lb must be one of 40, 50, 60, 80")
    if not 0 <= waste_pct <= 100:
        raise ValueError("waste_pct must be between 0 and 100")
    raw = sum(zone_volume_ft3(r) for r in rows)
    if raw <= 0:
        raise ValueError("net job volume must be positive")
    estimated_ft3 = raw * (1 + waste_pct / 100.0)
    return {
        "job_id": rows[0]["job_id"],
        "zone_count": len(rows),
        "raw_volume_ft3": raw,
        "waste_pct": waste_pct,
        "estimated_volume_ft3": estimated_ft3,
        "estimated_volume_yd3": estimated_ft3 / FT3_PER_YD3,
        "estimated_volume_m3": estimated_ft3 / FT3_PER_YD3 * M3_PER_YD3,
        "order_yd3": ceil_increment(estimated_ft3 / FT3_PER_YD3, order_increment_yd3),
        "bag_size_lb": bag_lb,
        "bags": math.ceil((estimated_ft3 / BAG_YIELDS_FT3[bag_lb]) - 1e-12),
        "placed_weight_lb": estimated_ft3 * density_lb_ft3,
    }


def summarize(rows, **kwargs):
    grouped = defaultdict(list)
    for row in rows:
        grouped[row["job_id"]].append(row)
    return [estimate_job(grouped[job], **kwargs) for job in sorted(grouped)]


def main(argv=None):
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--format", choices=["csv", "json"], default="csv")
    parser.add_argument("--waste", type=float, default=10.0)
    parser.add_argument("--bag", type=int, default=80)
    parser.add_argument("--increment", type=float, default=0.25)
    args = parser.parse_args(argv)
    with open(args.input, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    result = summarize(rows, waste_pct=args.waste, bag_lb=args.bag, order_increment_yd3=args.increment)
    if args.format == "json":
        with open(args.output, "w", encoding="utf-8") as f:
            json.dump(result, f, indent=2)
    else:
        with open(args.output, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(result[0]))
            writer.writeheader()
            writer.writerows(result)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
