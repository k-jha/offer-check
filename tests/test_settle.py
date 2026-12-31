import unittest

from splitbill import Payment, settle


class SettleTest(unittest.TestCase):
    def test_two_people_pay_one(self) -> None:
        self.assertEqual(
            settle({"ana": 666, "ben": -400, "cy": -266}),
            [Payment("ben", "ana", 400), Payment("cy", "ana", 266)],
        )


if __name__ == "__main__":
    unittest.main()
