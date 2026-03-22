""" Module containing unit tests for the MultipleChoiceCard class.
Tests attributes, get_options method, and display method using unittest.
Patch and StringIO are used to capture and mock output for testing.
"""

import unittest
from card_multiple_choice import MultipleChoiceCard
from io import StringIO
from unittest.mock import patch

''' testing class for multiple choice card class, tests the constructor to check if question answer and options attributes are correctly initialized, tests get options method to check if it returns correct options and then tests display method too'''
class TestMultipleChoiceCard(unittest.TestCase):
    """ Unit test class for the MultipleChoiceCard class. """

    def setUp(self):
        self.options = {
            "A": "Paris",
            "B": "London",
            "C": "Rome",
            "D": "Berlin"
        }
        self.card = MultipleChoiceCard(
            "What is the capital of France?", "Paris", self.options
        )
    '''setup method to initlaize objects of multiple choice card class with question answer and options attributes to be used in subsequent tests'''       

    def test_attributes(self):
        self.assertEqual(self.card.question, "What is the capital of France?")
        self.assertEqual(self.card.answer, "Paris")
        self.assertEqual(self.card.options, self.options)
    ''' test method to check if multiple choice card object is initialized with correct question answer attributes using assert equal'''

    def test_get_options(self):
        self.assertEqual(self.card.get_options(), ["A", "B", "C", "D"])
    ''' test method to check if get options method returns correct options for multiple choice card class should return a list of the keys of the options dictionary'''

    @patch("sys.stdout", new_callable=StringIO)
    def test_display(self, mock_output):
        self.card.display()
        output = mock_output.getvalue()
    
        self.assertIn("Question: What is the capital of France?", output)
        self.assertIn("A: Paris", output)
        self.assertIn("B: London", output)
        self.assertIn("C: Rome", output)
        self.assertIn("D: Berlin", output)
    ''' test method to check if display method shows the correct output for the multiple choice card class, patch is used to capture the output of the display method and assert statemennts are used to check if expected = actual'''

''' file contains unittest for all MCQ test cases'''

