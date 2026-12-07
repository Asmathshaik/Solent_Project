"""
This module is responsible for processing the data.  It will largely contain functions that will recieve the overall dataset and 
perfrom necessary processes in order to provide the desired result in the desired format.
It is likely that most sections will require functions to be placed in this module.
"""

import csv

def load_data(filepath):
    """Loads the Disneyland dataset from a CSV file and returns a list of dictionaries."""
    reviews = []
    try:
        with open(filepath, mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                reviews.append(row)
        return reviews
    except FileNotFoundError:
        print(f"Error: Could not find the file at {filepath}")
        return []

def get_review_count(reviews):
    """Returns the total number of reviews."""
    return len(reviews)
