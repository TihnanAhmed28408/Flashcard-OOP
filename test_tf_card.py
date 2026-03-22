""" Module containing unit tests for the TrueFalseCard class.
Tests the constructor to ensure question, answer, and options are correctly initialized.
"""

import unittest
''' imports unittest module to create test cases for true and false card classes '''
from card_true_false import TrueFalseCard
''' imports the true false card class '''

'''class testtrue false defines test cases for true false card class, tests the constructor to check if question answer and options attributes are correctly initializesdf'''
class TestTrueFalseCard(unittest.TestCase):
    """ Unit test class for the TrueFalseCard class. """

    def test_constructor(self):
        card = TrueFalseCard("The Earth is flat.", "False")
        self.assertEqual(card.question, "The Earth is flat.")
        self.assertEqual(card.answer, "False")
        self.assertEqual(card.options, {"T": "True", "F": "False"})
    ''' test method to check if true false card object is initialized properly with correct question answer and optios attributes and usees assert equal to compare expected values with actual values'''

if __name__ == "__main__":
    unittest.main()
    ''' runs the test cases to show detailed outputs and results of tests'''

''' testing class for true false card class'''
