import unittest

from split import allocate, parse_amount


class SplitTests(unittest.TestCase):
    def test_weighted_split(self):
        self.assertEqual(allocate(parse_amount("100.01"), [2, 1, 1]), [5001, 2500, 2500])

    def test_tie_goes_to_first_person(self):
        self.assertEqual(allocate(1, [1, 1, 1]), [1, 0, 0])

    def test_rejects_fractional_paise_and_zero_weights(self):
        with self.assertRaises(ValueError):
            parse_amount("10.001")
        with self.assertRaises(ValueError):
            allocate(100, [1, 0])
