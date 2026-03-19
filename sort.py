import unittest

def sort(width, height, length, mass):
    """
    Evaluates the dimensions and mass of a package and dispatches it to the correct stack.
    
    Args:
        width (float/int): Width of the package in cm.
        height (float/int): Height of the package in cm.
        length (float/int): Length of the package in cm.
        mass (float/int): Mass of the package in kg.
        
    Returns:
        str: The name of the stack ("STANDARD", "SPECIAL", or "REJECTED").
    """
    
    # 1. Edge Case Handling: Physical objects must have positive dimensions and mass
    if any(val <= 0 for val in (width, height, length, mass)):
        raise ValueError("Invalid package: Dimensions and mass must be greater than zero.")

    # 2. Determine base criteria
    volume = width * height * length
    
    is_bulky = volume >= 1000000 or any(dim >= 150 for dim in (width, height, length))
    is_heavy = mass >= 20

    # 3. Sorting Logic
    if is_bulky and is_heavy:
        return "REJECTED"
    elif is_bulky or is_heavy:
        return "SPECIAL"
    else:
        return "STANDARD"


class TestPackageSorter(unittest.TestCase):

    def test_standard_package(self):
        # Not bulky, not heavy
        self.assertEqual(sort(100, 100, 50, 10), "STANDARD")

    def test_special_bulky_by_volume(self):
        # Volume is exactly 1,000,000 cm³, mass is under 20 kg
        self.assertEqual(sort(100, 100, 100, 10), "SPECIAL")

    def test_special_bulky_by_dimension(self):
        # Volume is small, but width is 150 cm
        self.assertEqual(sort(150, 10, 10, 10), "SPECIAL")

    def test_special_heavy(self):
        # Dimensions are small, but mass is 20 kg
        self.assertEqual(sort(10, 10, 10, 20), "SPECIAL")

    def test_rejected_package(self):
        # Both heavy (>= 20kg) and bulky (volume >= 1,000,000)
        self.assertEqual(sort(100, 100, 100, 25), "REJECTED")
        # Both heavy (>= 20kg) and bulky (dimension >= 150)
        self.assertEqual(sort(150, 10, 10, 25), "REJECTED")

    def test_edge_cases_just_under_limits(self):
        # Just under all limits to ensure strictly greater-than/equal-to logic is sound
        self.assertEqual(sort(149, 149, 45, 19.9), "STANDARD")

    def test_invalid_inputs(self):
        # Testing zero or negative values
        with self.assertRaises(ValueError):
            sort(0, 100, 100, 10)
        with self.assertRaises(ValueError):
            sort(100, 100, 100, -5)

if __name__ == '__main__':
    # Running the tests automatically when the script is executed
    unittest.main(verbosity=2)