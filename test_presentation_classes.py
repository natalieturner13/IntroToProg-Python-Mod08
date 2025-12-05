# ------------------------------------------------------------------------------------------------- #
# Title: Assignment08 - test presentation classes
# # Description: file for unit testing presentation classes script
# ChangeLog: (Who, When, What)
# Natalie Turner, 12/4/2025, Completed assignment
# ------------------------------------------------------------------------------------------------- #

import unittest
from unittest.mock import patch

from data_classes import Employee
from presentation_classes import IO

class TestIO(unittest.TestCase):
    def setUp(self):
        self.employee_data = []

    def test_input_menu_choice(self):
        # Simulate user input '2' and check if the function returns '2'
        with patch('builtins.input', return_value='2'):
            choice = IO.input_menu_choice()
            self.assertEqual(choice, '2')

    def test_input_employee_data(self):
        # Simulate user input for student data
        with patch('builtins.input', side_effect=['John', 'Doe', '2025-12-04', 3]):
            IO.input_employee_data(self.employee_data, employee_type=Employee)
            self.assertEqual(len(self.employee_data), 1)
            self.assertEqual(self.employee_data[0].first_name, 'John')
            self.assertEqual(self.employee_data[0].last_name, 'Doe')
            self.assertEqual(self.employee_data[0].review_date, '2025-12-04')
            self.assertEqual(self.employee_data[0].review_rating, 3)

        # Simulate invalid date input
        with patch('builtins.input', side_effect=['Alice', 'Smith', '2025/11/10',3]):
            IO.input_employee_data(self.employee_data, employee_type=Employee)
            self.assertEqual(len(self.employee_data), 1)  # Data should not be added due to invalid input

        with patch('builtins.input', side_effect=['Alice', 'Smith', '2025-11-10',9]):
            IO.input_employee_data(self.employee_data, employee_type=Employee)
            self.assertEqual(len(self.employee_data), 1)  # Data should not be added due to invalid input

if __name__ == "__main__":
    unittest.main()