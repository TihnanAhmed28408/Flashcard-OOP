""" Module to test the FillInTheBlank card class using unittest. """

import unittest
from card_fill_in_blank import FillInTheBlank
''' imports unittest to create test cases and card fill in the blank to test fill in the blank card classes '''


class TestFillInTheBlank(unittest.TestCase):
    ''' testing class for fill in the blank card class , tests the constructor to check if question and answer attriibutes are correctly initlaizes and tests check answer method to check if case sensitive and get options method if it returns correct options'''

    def setUp(self):
        ''' setup method'''
        self.card = FillInTheBlank("Capital of Italy?", "Rome")
    ''' setup method to initialize a fill in the blank card object with question and answer attributes to be used in subsequent tests'''

    def test_attributes(self):
        ''' test attributes'''
        self.assertEqual(self.card.question, "Capital of Italy?")
        self.assertEqual(self.card.answer, "Rome")
    ''' test method to check if fill in th eblank card object is initialized with correct question and answer attributes using asser equal to compare expected values to the actual values '''

    def test_check_answer_case_sensitive(self):
        ''' test chekc answerf'''
        self.assertTrue(self.card.check_answer("Rome"))
        self.assertFalse(self.card.check_answer("rome"))
    ''' test method to check if check answer method is case sensitive, shoudd return true when user input matches the correct answer and false when user input does not match correct answer'''

    def test_get_options(self):
        ''' test get options'''
        self.assertEqual(self.card.get_options(), ["short answer"])
    ''' test method to check if get options method returns correct options for fill in the blnka card class should return a list string with short canswer '''


if __name__ == "__main__":
    unittest.main()
    ''' runs the test cases to show detaile output and results of the tests '''