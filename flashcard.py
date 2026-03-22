'''flashcard class'''
class Flashcard:
    """
    Represents a basic flashcard with a question and answer.
    Provides methods to display the question, check the user's answer,
    and return a string representation of the answer.
    Serves as the base class for other types of flashcards.
    """
    
    ''' constructor method to initialize the question and answer attributes of the flashcard obj'''
    def __init__(self, question, answer):
        ''' init methiodm constructor method for init method'''
        self.question = question
        self.answer = answer

    ''' method to return a string representation of the answer, used in study session class later on to display the correct answer for user '''
    def __str__(self):
        ''' str method to return a string representation of the answer '''
        return f"Answer: {self.answer}"
    ''' method to return the answer formatted as a string, used in study session class later on to display the correct answer for user '''

    def check_answer(self, user_input):
        ''' method to check if user input matches correct answer'''
        return user_input.lower() == self.answer.lower()
    ''' method to check if the user's input matches the correct answer, it converts both user input and correct answer to lowercase to make the comparison case insenstive'''

    def display(self):
        ''' disp method to display flashcard question'''
        print(f"Question: {self.question}")
    
    ''' method to display the question of the flashcard, used later on in study session to displayt the quesition to the user when itearing through cards list'''