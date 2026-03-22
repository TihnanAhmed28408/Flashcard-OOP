""" Module containing unit tests for the Flashcard class.
Tests the attributes and methods, and all logical branches of the Flashcard class
to ensure it functions correctly.
"""

import unittest
from io import StringIO
import sys
from flashcard import Flashcard
from unittest.mock import patch
''' importing necessary modules for testing, unittest for creating test cases and flashcard to test the flashcard class'''

class TestFlashcard(unittest.TestCase):
    """ Unit test class for the Flashcard class. """

    def setUp(self):
        self.card = Flashcard("What is the capital of France?", "Paris")
    ''' setup method to initialize the flashcard objects with question and answer attributes to be used in subsequent tests'''

    def test_init(self):
        self.assertEqual(self.card.question, "What is the capital of France?")
        self.assertEqual(self.card.answer, "Paris")
    ''' test method to check if flashcard object is initlaizes with the correct attributes'''

    def test_str(self):
        self.assertEqual(str(self.card), "Answer: Paris")
    ''' test method to check if string representation of flashcard object returns the correct formatted answer'''

    def test_check_answer_correct(self):
        self.assertTrue(self.card.check_answer("Paris"))
    ''' test method to check if check answer method reyturns true when user input matches teh correct answer, should be case insentive contrary to the flashcard answer attribute'''

    def test_check_answer_case_insensitive(self):
        self.assertTrue(self.card.check_answer("paris"))
    ''' test methood to check if check answer method is case insentitive'''

    def test_check_answer_incorrect(self):
        self.assertFalse(self.card.check_answer("London"))
    ''' test method to check if method returns false when user input does not match the correct answer'''

    @patch("sys.stdout", new_callable = StringIO)
    def test_display(self):
        
        output = StringIO()
        sys.stdout = output

        self.card.display()
        self.assertIn("Question: What is the capital of France?", output.getvalue())
    ''' using StringIO to capture the output of the display method and check if it correctly displays the question of the flashcard object, testing the display method using patch to capture output from a mock object and then running subeseuqent test'''

if __name__ == "__main__":
    unittest.main()
    ''' runs the test cases to show more detailed output and test results '''