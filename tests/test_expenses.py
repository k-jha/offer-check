import unittest

from splitbill import Expense, balances, split_evenly


class SplitTest(unittest.TestCase):
    def test_the_shares_add_up(self) -> None:
        self.assertEqual(split_evenly(1000, ("ana", "ben", "cy")), {"ana": 334, "ben": 333, "cy": 333})

    def test_nobody_is_an_error(self) -> None:
        with self.assertRaises(ValueError):
            split_evenly(1000, ())

    def test_balances_add_up_to_zero(self) -> None:
        found = balances([Expense("ana", 1000, ("ana", "ben", "cy"))])
        self.assertEqual(found, {"ana": 666, "ben": -333, "cy": -333})


if __name__ == "__main__":
    unittest.main()
