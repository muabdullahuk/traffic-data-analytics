from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from traffic import analyse


class Junctions(unittest.TestCase):
    def test_hourly_scope(self):
        with TemporaryDirectory() as folder:
            csv = Path(folder)/'sample.csv'
            csv.write_text('JunctionName,Date,timeOfDay,travel_Direction_in,travel_Direction_out,Weather_Conditions,JunctionSpeedLimit,VehicleSpeed,VehicleType,elctricHybrid\n'
                           'Elm Avenue/Rabbit Road,01/01/2024,10:00:01,S,N,Heavy Rain,30,31,Buss,False\n'
                           'Hanley Highway/Westway,01/01/2024,10:49:30,E,E,Light Rain,30,30,Bicycle,True\n')
            row, _, _ = analyse(csv)
            self.assertEqual((row['rain_hours'],row['hanley_peak'],row['elm_north_bus']), (1,1,1))

    def test_hourly_snapshot(self):
        import csv
        import json
        root = Path(__file__).parent
        rows = json.loads((root / "hourly.json").read_text())
        with (root / "summary.csv").open() as source:
            summary = list(csv.DictReader(source))
        self.assertEqual(len(rows), 3)
        for (row, elm, hanley), record in zip(rows, summary, strict=True):
            self.assertEqual({k: str(v) for k, v in row.items()}, record)
            self.assertEqual((len(elm), len(hanley)), (24, 24))
            self.assertEqual((sum(elm), sum(hanley)), (row["elm"], row["hanley"]))
            self.assertEqual(max(hanley), row["hanley_peak"])
