from traffic import surveys, analyse
from unittest import TestCase, main, skipUnless
from tempfile import TemporaryDirectory
from pathlib import Path


class TrafficTests(TestCase):
    @skipUnless((Path(__file__).parent / 'data').is_dir(), 'Local coursework inputs required')
    def test_counts(self):
        rows = surveys()
        self.assertEqual([r["records"] for r, _, _ in rows], [1037, 101, 1334])
        for r, elm, hanley in rows:
            self.assertEqual(sum(elm) + sum(hanley), r["records"])

    @skipUnless((Path(__file__).parent / 'data').is_dir(), 'Local coursework inputs required')
    def test_vehicle_classes(self):
        self.assertEqual([r["two_wheelers"] for r, _, _ in surveys()], [401, 29, 503])

    @skipUnless((Path(__file__).parent / 'data').is_dir(), 'Local coursework inputs required')
    def test_distinct_wet_hours(self):
        self.assertEqual([r["rain_hours"] for r, _, _ in surveys()], [0, 3, 6])

    @skipUnless((Path(__file__).parent / 'data').is_dir(), 'Local coursework inputs required')
    def test_hanley_only(self):
        self.assertEqual([r["hanley_peak"] for r, _, _ in surveys()], [39, 5, 71])

    def test_empty(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "empty.csv"
            path.touch()
            with self.assertRaises(ValueError):
                analyse(path)


if __name__ == "__main__":
    main()
