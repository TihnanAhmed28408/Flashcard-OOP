'''import mcq class'''
from card_multiple_choice import MultipleChoiceCard
'''import'''

class TrueFalseCard(MultipleChoiceCard):
    """
    Defines the TrueFalseCard class which inherits from MultipleChoiceCard.
  
    """
    
    def __init__(self, question, answer):
        """
        Constructor for TrueFalseCard.

        Initializes the True/False card with question and answer attributes,
        creates a default options dictionary with keys "T" and "F",
        and calls the superclass constructor to inherit from MultipleChoiceCard.

        """
        options = {"T": "True", "F": "False"}
        super().__init__(question, answer, options)
    
    ''' constructor method'''

'''class for T F '''




