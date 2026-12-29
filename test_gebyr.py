import unittest

from gebyr import gebyr, total_med_gebyr


class TestGebyr(unittest.TestCase):
    def test_gebyr_1000(self):
        self.assertEqual(gebyr(1000), 250.0)

    def test_total_1000(self):
        self.assertEqual(total_med_gebyr(1000), 1250.0)


if __name__ == "__main__":
    unittest.main()
