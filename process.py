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
def get_reviews_by_park(reviews, park_name):
    """Returns a list of all reviews for a specific park."""
    park_reviews = []
    for review in reviews:
        if review['Branch'].lower() == park_name.lower():
            park_reviews.append(review)
    return park_reviews

def count_reviews_by_country(reviews, park_name, country_name):
    """Counts reviews for a specific park from a specific country."""
    count = 0
    for review in reviews:
        if review['Branch'].lower() == park_name.lower() and review['Reviewer_Location'].lower() == country_name.lower():
            count += 1
    return count

def get_average_rating_by_year(reviews, park_name, year):
    """Calculates the average rating for a park in a specific year."""
    total_rating = 0
    count = 0
    for review in reviews:
        # The Year_Month column usually looks like '2018-01' or '2018-1', so we check if it starts with the year
        if review['Branch'].lower() == park_name.lower() and review['Year_Month'].startswith(str(year)):
            total_rating += int(review['Rating'])
            count += 1
            
    if count == 0:
        return 0.0 # Prevent division by zero if no reviews found
        
    return total_rating / count