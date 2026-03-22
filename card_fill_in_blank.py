''' importing relevant classes and importing the parent class flashcard to set up inheritance and super init method'''
from flashcard import Flashcard

''' setting up our fill in the blank class for our program, which has attributes self question and answer '''
class FillInTheBlank(Flashcard):
    ''' 
    FillInTheBlank card class.
    Stores a question and its correct answer.
    Provides methods to display the question, check an answer,
    '''
    def __init__(self, question, answer):
        ''' constructor method where it calls the superclass constructor to inherit our question and answer for our child class '''
        super().__init__(question, answer)

    def check_answer(self, user_input):
        ''' check answer method is case sensitive and overrides the previous method '''
        return user_input == self.answer 

    def get_options(self):
        ''' get options has self as only parameter and returns string "short answer" '''
        return ["short answer"]

''' class for FB cards '''


    

  

    
    

        

