"""Recalculate traffic metrics from a single survey CSV. Python 3.10+."""
import csv
from collections import Counter
from datetime import datetime
from pathlib import Path

ELM = "Elm Avenue/Rabbit Road"
HANLEY = "Hanley Highway/Westway"
DATA = Path(__file__).parent / "data"


def analyse(path):
    counts, hourly, rain = Counter(), Counter(), set()
    survey = None
    with path.open(encoding="utf-8-sig", newline="") as stream:
        for line, row in enumerate(csv.DictReader(stream), 2):
            date = datetime.strptime(row["Date"], "%d/%m/%Y").date()
            hour = datetime.strptime(row["timeOfDay"], "%H:%M:%S").hour
            junction = row["JunctionName"].strip()
            vehicle = row["VehicleType"].strip().lower()
            electric = row["elctricHybrid"].strip().lower()
            if survey and date != survey:
                raise ValueError(f"{path}:{line}: expected one survey date")
            if junction not in (ELM, HANLEY) or electric not in ("true", "false"):
                raise ValueError(f"{path}:{line}: unexpected junction or power flag")
            survey = date
            hourly[junction, hour] += 1
            counts["records"] += 1
            counts["trucks"] += vehicle == "truck"
            counts["electric_hybrid"] += electric == "true"
            counts["two_wheelers"] += vehicle in {"bicycle", "motorcycle", "scooter"}
            counts["speeding"] += int(row["VehicleSpeed"]) > int(row["JunctionSpeedLimit"])
            counts["straight"] += row["travel_Direction_in"] == row["travel_Direction_out"]
            if junction == ELM:
                counts["scooters"] += vehicle == "scooter"
                counts["north_bus"] += vehicle in {"bus", "buss"} and row["travel_Direction_out"] == "N"
            if row["Weather_Conditions"].strip().lower() in {"rain", "heavy rain", "light rain"}:
                rain.add(hour)
    if not survey:
        raise ValueError(f"{path}: no observations")
    elm, hanley = ([hourly[j, h] for h in range(24)] for j in (ELM, HANLEY))
    peak = max(hanley)
    return dict(date=survey.isoformat(), records=counts["records"], elm=sum(elm),
                hanley=sum(hanley), two_wheelers=counts["two_wheelers"],
                trucks=counts["trucks"], electric_hybrid=counts["electric_hybrid"],
                speeding=counts["speeding"], straight=counts["straight"],
                elm_scooters=counts["scooters"], elm_north_bus=counts["north_bus"],
                rain_hours=len(rain), hanley_peak=peak,
                peak_hours=" ".join(f"{h:02d}:00" for h, v in enumerate(hanley) if peak and v == peak)), elm, hanley


def surveys():
    return [analyse(p) for p in sorted(DATA.glob("traffic_data*.csv"))]


if __name__ == "__main__":
    import sys
    results = surveys()
    if not results:
        sys.exit("No traffic surveys in data/. See README.md for the offline example.")
    writer = csv.DictWriter(sys.stdout, fieldnames=list(results[0][0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(row for row, _, _ in results)
