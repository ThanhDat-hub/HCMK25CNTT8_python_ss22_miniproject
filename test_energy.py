import unittest
from energy_logic import calculate_energy_financials


class TestEnergy(unittest.TestCase):

    def test_calculate_energy(self):
        devices = [
            {'id': 'A1', 'location': 'X',
             'old_index': 0, 'new_index': 1000, 'status': 'Normal'},
            {'id': 'A2', 'location': 'Y',
             'old_index': 0, 'new_index': 2000, 'status': 'Normal'}
        ]

        kwh, discount, cost = calculate_energy_financials(devices)

        self.assertEqual(kwh, 3000)
        self.assertEqual(discount, 0)

    def test_discount_case(self):
        devices = [
            {'id': 'A1', 'location': 'X',
             'old_index': 0, 'new_index': 30000, 'status': 'Normal'},
            {'id': 'A2', 'location': 'Y',
             'old_index': 0, 'new_index': 25000, 'status': 'Normal'}
        ]

        kwh, discount, cost = calculate_energy_financials(devices)

        self.assertEqual(discount, 3)


if __name__ == "__main__":
    unittest.main()