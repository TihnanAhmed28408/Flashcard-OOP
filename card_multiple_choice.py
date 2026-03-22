''' importts'''
from flashcard import Flashcard
''' imports'''
class MultipleChoiceCard(Flashcard):
    """
    Defines the MultipleChoiceCard class which inherits from the Flashcard class.
    Initializes the multiple choice card with question, answer, and options attributes.
    Provides methods to display the question with options and retrieve option keys.
    """

    def __init__(self, question, answer, options):
        """
        Constructor method for MultipleChoiceCard.

        Calls the superclass constructor to inherit question and answer,
        and initializes the options attribute for the MCQ card.
        
        """
        super().__init__(question, answer)
        self.options = options

    def display(self):
        """
        Display the question and all multiple choice options.

        Overrides the display method from Flashcard.
        Calls the super().display() method to show the question, 
        and iterates through the options dictionary to print key-value pairs.
        """
        super().display()
        for key, value in self.options.items():
            print(f"{key}: {value}")

    def get_options(self):
        """
        Returns the keys of the options dictionary as a list.

        
        """
        return list(self.options.keys())
    
    ''' methood get options'''

''' method to returns keys of dic'''