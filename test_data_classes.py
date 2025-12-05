# ------------------------------------------------------------------------------------------------- #
# Title: Assignment08 - test data classes
# # Description: file for unit testing data classes script
# ChangeLog: (Who, When, What)
# Natalie Turner, 12/4/2025, Completed assignment
# ------------------------------------------------------------------------------------------------- #

import unittest
from data_classes import Person, Employee


class TestPerson(unittest.TestCase):

    def test_person_init(self):  # Tests the constructor
        person = Person("John", "Doe")
        self.assertEqual(person.first_name, "John")
        self.assertEqual(person.last_name, "Doe")

    def test_person_invalid_name(self):  # Test the first and last name validations
        with self.assertRaises(ValueError):
            person = Person("123", "Doe")
        with self.assertRaises(ValueError):
            person = Person("John", "123")

    def test_person_str(self):
        person = Person("John", "Doe")
        self.assertEqual(str(person), "John,Doe")


class TestEmployee(unittest.TestCase):

    def test_Employee_init(self):  # Tests the constructor
        employee = Employee("Alice", "Smith", "2025-11-10", 3)
        self.assertEqual(employee.first_name, "Alice")
        self.assertEqual(employee.last_name, "Smith")
        self.assertEqual(employee.review_date, "2025-11-10")
        self.assertEqual(employee.review_rating, 3)

    def test_date_invalid_format(self):  # Test the first and last name validations
        employee = Employee("Alice", "Smith", "2025-11-10", 3)
        with self.assertRaises(ValueError):
            employee.review_date = "2025/11/10"

    def test_rating_invalid_format(self):  # Test the first and last name validations
        employee = Employee("Alice", "Smith", "2025-11-10", 3)
        with self.assertRaises(ValueError):
            employee.review_rating = "9"


if __name__ == '__main__':
    unittest.main()

