# Hourly traffic at two junctions

Across 2,472 vehicle observations, Hanley Highway peaked at 18:00 on both 15 and 21 June. The middle day has only 101 records. Check coverage before interpreting the difference as a demand effect.

| June 2024 | Records | Two-wheelers | Wet hours | Hanley peak count |
|---|---:|---:|---:|---:|
| 15 | 1,037 | 401 | 0 | 39 |
| 16 | 101 | 29 | 3 | 5 |
| 21 | 1,334 | 503 | 6 | 71 |

The revised analysis separates junctions, counts distinct clock hours with any reported rain and includes motorcycles, bicycles and scooters. The source spells bus as Buss. Open [the offline chart](traffic.html) in a browser after downloading. [Aggregate CSV](summary.csv) is available without the source files.

## Run locally

Use Python 3.11+ and the original three traffic_dataDDMMYYYY.csv files under data/. Expected fields are listed in traffic.py. Five regression tests check the supplied surveys. No external libraries are required.

```bash
python traffic.py
python chart.py
python -m unittest -v
```

## Provenance and scope

Portfolio adaptation of university work with AI-assisted redevelopment and testing. Source records are omitted. Use only authorised inputs and keep them outside the repository.
