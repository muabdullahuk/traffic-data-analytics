# Hourly traffic at two junctions

Across 2,472 vehicle observations, Hanley Highway peaked at 18:00 on both 15 and 21 June. The middle day has only 101 records. Check coverage before interpreting the difference as a demand effect.

| June 2024 | Records | Two-wheelers | Wet hours | Hanley peak count |
|---|---:|---:|---:|---:|
| 15 | 1,037 | 401 | 0 | 39 |
| 16 | 101 | 29 | 3 | 5 |
| 21 | 1,334 | 503 | 6 | 71 |

The revised analysis separates junctions, counts distinct clock hours with any reported rain and includes motorcycles, bicycles and scooters. The source spells bus as Buss. Open [the offline chart](traffic.html) in a browser after downloading. [Aggregate CSV](summary.csv) is available without the source files.

## Coverage check

On 16 June, Elm recorded 52 vehicles and Hanley recorded 49. On 15 June those figures were 494 and 543. Both junctions show the drop, so check survey hours at both sites before using 16 June for staffing or capacity decisions. The three dates alone cannot distinguish a change in demand from a recording gap.

## Run locally

With Python 3.11+, run `python chart.py` to rebuild the offline chart from [hourly counts](hourly.json). Each entry contains the daily summary followed by 24 counts for Elm and 24 for Hanley, starting at midnight. Zero counts cannot distinguish a quiet hour from a gap in recording.

To verify against the original three traffic_dataDDMMYYYY.csv files, place authorised copies under the ignored `data/` directory and run the commands below. Without these files four source-dependent tests skip. The aggregate and sample checks run offline.

```bash
python traffic.py
python chart.py --source
python -m unittest -v
```

## Provenance and scope

Portfolio adaptation of university work. Source records are omitted. Use only authorised inputs and keep them outside the repository.
