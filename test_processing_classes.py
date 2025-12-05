# ------------------------------------------------------------------------------------------------- #
# Title: Assignment08 - test processing classes
# # Description: File for unit testing processing classes script
# ChangeLog: (Who, When, What)
# Natalie Turner, 12/4/2025, Completed assignment
# ------------------------------------------------------------------------------------------------- #

import unittest
import tempfile
import json
import data_classes as data
from processing_classes import FileProcessor

class TestFileProcessor(unittest.TestCase):
    def setUp(self):
        # Create a temporary file for testing
        self.temp_file = tempfile.NamedTemporaryFile(delete=False)
        self.temp_file_name = self.temp_file.name
        self.employee_data = []

    def tearDown(self):
        # Clean up and delete the temporary file
        self.temp_file.close()

    def test_read_data_from_file(self):
        # Create some sample data and write it to the temporary file
        sample_data = [
            {"FirstName": "John", "LastName": "Doe", "ReviewDate": "2025-11-10", "ReviewRating" : 1},
            {"FirstName": "Alice", "LastName": "Smith", "ReviewDate": "2025-12-04", "ReviewRating" : 2},
        ]
        with open(self.temp_file_name, "w") as file:
            json.dump(sample_data, file)

        # Call the read_data_from_file method and check if it returns the expected data
        FileProcessor.read_employee_data_from_file(self.temp_file_name, self.employee_data, employee_type=data.Employee)

        # Assert that the employee_data list contains the expected employee objects
        self.assertEqual(len(self.employee_data), len(sample_data))
        self.assertEqual(self.employee_data[0].review_date, "2025-11-10")
        self.assertEqual(self.employee_data[0].review_rating, 1)

    def test_write_data_to_file(self):
        # Create some sample employee objects
        sample_employee = [
            data.Employee("John", "Doe", "2025-11-10", 1),
            data.Employee("Alice", "Smith", "2025-12-04", 2),
        ]

        # Call the write_data_to_file method to write the data to the temporary file
        FileProcessor.write_employee_data_to_file(self.temp_file_name, sample_employee)

        # Read the data from the temporary file and check if it matches the expected JSON data
        with open(self.temp_file_name, "r") as file:
            file_data = json.load(file)

        self.assertEqual(len(file_data), len(sample_employee))
        self.assertEqual(file_data[1]["ReviewDate"], "2025-12-04")
        self.assertEqual(file_data[0]["ReviewRating"], 1)

if __name__ == "__main__":
    unittest.main()