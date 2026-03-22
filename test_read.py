""" Module containing unit tests for the ReadCSV class.
Tests class initialization and the read_data method to ensure
it correctly reads data from a CSV file and returns a list of dictionaries.
"""

import unittest
from read_csv import ReadCSV

''' testing class for read csv class'''
class TestReadCSV(unittest.TestCase):
    """ Unit test class for the ReadCSV class. """

    def setUp(self):
        self.reader = ReadCSV()
        self.filename = "test.csv"
        ''' setup method to initialize an object for testing'''
        with open(self.filename, "w") as f:
            f.write("Question,Answer,Card Type\n")
            f.write("Q1,A1,Fill in the Blank\n")
        ''' creates a test csv file with one row of data to be used in testing data read method of csv file'''

    def test_init(self):
        self.assertEqual(self.reader.data, [])
        ''' test method to check if read csv class is initialized with empty list for data attribute using assert equal'''

    def test_read_data(self):
        result = self.reader.read_data(self.filename)
        self.assertIsInstance(result, list)
        self.assertEqual(result[0]["Question"], "Q1")
        ''' test method to check if read data method reads data from csv file correctly and returns list of dictionaries with correct keys and values, assert statements are used to check if expected  = actual ''' 

if __name__ == "__main__":
    unittest.main()
    ''' runs the test cases to show detailed output and results of the tests'''

''' file contains unit tests for read csv class tests'''
