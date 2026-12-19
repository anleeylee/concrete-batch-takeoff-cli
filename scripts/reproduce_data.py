"""Regenerate the derived companion data; source-listed tables remain unchanged."""
from concrete_batch_takeoff import estimate_job
import csv, math
from pathlib import Path
sizes=[(10,10),(12,12),(20,10),(20,20),(24,24),(12,16),(16,16),(24,12),(30,20),(10,30)]
rows=[]
for length,width in sizes:
    for thick in (4,5,6):
        z=dict(job_id=f"SLAB-{length}X{width}-{thick}IN",shape="rectangle",operation="add",length_ft=str(length),width_ft=str(width),thickness_in=str(thick),quantity="1")
        r=estimate_job([z]); rows.append(r)
out=Path(__file__).resolve().parents[1]/"data"/"slab_takeoff_reference.csv"
with out.open("w",newline="",encoding="utf-8") as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print(f"Wrote {len(rows)} derived rows to {out}; source-listed bag yields are unchanged.")
