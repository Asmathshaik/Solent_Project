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

def get_review_counts_per_park(reviews):
    """Returns a dictionary with the total count of reviews for each park."""
    counts = {}
    for review in reviews:
        park = review['Branch']
        if park in counts:
            counts[park] += 1
        else:
            counts[park] = 1
    return counts

def get_top_countries_by_rating(reviews, park_name):
    """Returns a list of tuples (country, average_rating) for a park, sorted highest to lowest."""
    country_stats = {}
    
    # Make the park name match the CSV format (e.g., "Disneyland Paris" -> "Disneyland_Paris")
    park_search = park_name.replace(" ", "_").lower()
    
    for review in reviews:
        branch = review.get('Branch', '').lower()
        
        # Check if the branch matches
        if branch == park_search:
            country = review.get('Reviewer_Location', '')
            rating_str = review.get('Rating', '0')
            
            if not rating_str.isdigit():
                continue
                
            rating = int(rating_str)
            
            if country not in country_stats:
                country_stats[country] = {'total': 0, 'count': 0}
            
            country_stats[country]['total'] += rating
            country_stats[country]['count'] += 1
            
    averages = []
    for country, stats in country_stats.items():
        if stats['count'] >= 2: # Minimum two reviews requirement
            avg = stats['total'] / stats['count']
            averages.append((country, avg))
            
    # Sort the list by average rating in descending order
    averages.sort(key=lambda x: x[1], reverse=True)
    return averages[:10] # Return only the top 10

def get_average_ratings_by_month(reviews, park_name):
    """Returns a list of 12 average ratings, one for each month."""
    month_totals = [0] * 12
    month_counts = [0] * 12
    
    # Make the park name match the CSV format (e.g., "Disneyland Hong Kong" -> "Disneyland_HongKong")
    park_search = park_name.replace(" ", "_").lower()
    
    for review in reviews:
        if review.get('Branch', '').lower() == park_search:
            rating_str = review.get('Rating', '0')
            if not rating_str.isdigit():
                continue
            
            rating = int(rating_str)
            year_month = review.get('Year_Month', '')
            
            try:
                # The date looks like '2019-4'. We split by '-' and take the second part '4'
                month_index = int(year_month.split('-')[1]) - 1 
                month_totals[month_index] += rating
                month_counts[month_index] += 1
            except (IndexError, ValueError):
                continue
                
    averages = []
    for i in range(12):
        if month_counts[i] > 0:
            averages.append(month_totals[i] / month_counts[i])
        else:
            averages.append(0.0)
            
    return averages

def get_all_location_averages(reviews):
    """Returns a dictionary of average ratings for every reviewer location."""
    location_stats = {}
    
    for review in reviews:
        location = review.get('Reviewer_Location', 'Unknown')
        rating_str = review.get('Rating', '0')
        
        if not rating_str.isdigit():
            continue
            
        rating = int(rating_str)
        
        if location not in location_stats:
            location_stats[location] = {'total': 0, 'count': 0}
            
        location_stats[location]['total'] += rating
        location_stats[location]['count'] += 1
        
    averages = {}
    for location, stats in location_stats.items():
        averages[location] = round(stats['total'] / stats['count'], 2)
        
    return averages