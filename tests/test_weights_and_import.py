import tempfile
import unittest
from pathlib import Path

from splitbill import Expense, read_expenses, split_by_weight


class WeightTest(unittest.TestCase):
    def test_by_nights(self) -> None:
        self.assertEqual(split_by_weight(900, {"ana": 2, "ben": 1}), {"ana": 600, "ben": 300})


class ImportTest(unittest.TestCase):
    def test_reads_expenses(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "trip.csv"
            path.write_text("payer,amount,people\nana,12.50,ana; ben\nben,,ana\n", encoding="utf-8")
            self.assertEqual(read_expenses(path), [Expense("ana", 1250, ("ana", "ben"))])


if __name__ == "__main__":
    unittest.main()
