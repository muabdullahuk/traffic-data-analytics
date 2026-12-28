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
