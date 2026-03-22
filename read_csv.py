''' import csv mdoule '''
import csv

""" Module to read data from CSV files. Used in study session to load card data. """

class ReadCSV:
    """ Class to read data from CSV files and store it in a list. """
    
    def __init__(self):
        ''' init method'''
        self.data = []
    ''' constructor method to initialize the data attribute as an empty list to store and read data from csv file'''

    def read_data(self, filename):
        ''' read data method'''
        with open(filename) as csvfile:
            reader = csv.DictReader(csvfile)
            self.data = list(reader)
        return self.data
    ''' method to read data from csv file. takes filename as input, uses csv module to read data'''