""" Module containing unit tests for the StudySession class.
Tests the start method with different user input scenarios.
Uses patch and StringIO to simulate input and capture output.
"""

import unittest
from study_session import StudySession
from flashcard import Flashcard
from io import StringIO
from unittest.mock import patch

''' Testing class for study session class, initializes attributes and tests the start method of my study session class, simulates different scenarios based on user input and checks for correct output in each scenario'''
class TestStudySession(unittest.TestCase):
    """ Unit test class for the StudySession class. """

    def setUp(self):
        self.session = StudySession()
        self.card = Flashcard("Test?", "a")
        self.session.cards = [self.card]
    '''setup method used to initlaizise a study session object a flashcard object to run thorugh our subsequent tests'''

 
    @patch("sys.stdout", new_callable=StringIO)
    def test_correct_first_try(self, mock_output, mock_input):
        self.session.start()
        output = mock_output.getvalue()
        self.assertIn("Correct!", output)
    ''' test method to simulate user input of correct answer on first try, checks for correct output in this scenario'''


    @patch("sys.stdout", new_callable=StringIO)
    def test_correct_second_try(self, mock_output, mock_input):
        self.session.start()
        output = mock_output.getvalue()
        self.assertIn("Incorrect. Please try again.", output)
        self.assertIn("Correct!", output)
    ''' test method to simulate user input of the incorrect answer on first try and correct answer on second try, patch is used to simulate an input to capture output before running a test with assert statements  '''

    
    @patch("sys.stdout", new_callable=StringIO)
    def test_incorrect_both(self, mock_output, mock_input):
        self.session.start()
        output = mock_output.getvalue()
        self.assertIn("Incorrect. The correct answer is a.", output)
    ''' test method used to simulate user input of incorrect answer for both first and second try, checks for correct output in thus scenario'''

if __name__ == "__main__":
    unittest.main()
    '''runs the test cases to show more detailed output and results of the tests'''

''' testing class for study session class '''
