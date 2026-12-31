import unittest
from rent_model import FEATURES, load_data, train_model, split_rows, estimate, grouped_mae


class RentTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.df = load_data()
        cls.model = train_model(cls.df)
        cls.row = dict(district="Alatau", area_m2=39, rooms=1, floor=4,
                       total_floors=12, condition="new_or_recent",
                       furnishing="full", Distance_to_MUIT_km=7.95)

    def test_data(self):
        self.assertEqual((len(self.df), self.df.complex_group.nunique()), (254, 22))
        self.assertFalse(self.df.isna().any().any())
        self.assertEqual(len(FEATURES), 8)
        self.assertNotIn("complex_group", FEATURES)
        self.assertNotIn("monthly_rent_kzt", FEATURES)

    def test_split(self):
        parts = split_rows(self.df)
        self.assertEqual(list(map(len, parts)), [177, 38, 39])
        self.assertEqual(set().union(*map(set, parts)), set(range(254)))

    def test_example(self):
        self.assertAlmostEqual(estimate(self.model, self.df, self.row), 216732, delta=2)

    def test_invalid_inputs(self):
        for change in (dict(floor=13), dict(area_m2=-5), dict(rooms=1.5),
                       dict(district="unknown"), dict(Distance_to_MUIT_km=float("nan"))):
            with self.subTest(change=change), self.assertRaises(ValueError):
                estimate(self.model, self.df, {**self.row, **change})

    def test_grouped(self):
        self.assertAlmostEqual(grouped_mae(self.df), 119540, delta=2)


if __name__ == "__main__":
    unittest.main()
