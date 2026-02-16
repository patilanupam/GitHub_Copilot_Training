import unittest
from shipping_fn import calculate_shipping


class TestCalculateShipping(unittest.TestCase):
    def test_basic_shipping(self):
        # base_rate(5.0) + weight_rate(0.5*10) + distance_rate(0.1*100) = 5 + 5 + 10 = 20
        result = calculate_shipping(weight=10, distance=100)
        self.assertEqual(result, 20.0)

    def test_express_shipping(self):
        # (5.0 + 5 + 10) * 1.5 = 30
        result = calculate_shipping(weight=10, distance=100, express=True)
        self.assertEqual(result, 30.0)

    def test_zero_weight(self):
        # 5.0 + 0 + 10 = 15
        result = calculate_shipping(weight=0, distance=100)
        self.assertEqual(result, 15.0)

    def test_zero_distance(self):
        # 5.0 + 5 + 0 = 10
        result = calculate_shipping(weight=10, distance=0)
        self.assertEqual(result, 10.0)

    def test_zero_weight_and_distance(self):
        # base_rate only = 5.0
        result = calculate_shipping(weight=0, distance=0)
        self.assertEqual(result, 5.0)

    def test_rounding(self):
        # 5.0 + 0.5*3 + 0.1*7 = 5 + 1.5 + 0.7 = 7.2
        result = calculate_shipping(weight=3, distance=7)
        self.assertEqual(result, 7.2)

    def test_express_with_rounding(self):
        # (5.0 + 1.5 + 0.7) * 1.5 = 7.2 * 1.5 = 10.8
        result = calculate_shipping(weight=3, distance=7, express=True)
        self.assertEqual(result, 10.8)

    def test_large_values(self):
        # 5.0 + 0.5*1000 + 0.1*5000 = 5 + 500 + 500 = 1005
        result = calculate_shipping(weight=1000, distance=5000)
        self.assertEqual(result, 1005.0)


if __name__ == "__main__":
    unittest.main()