"""
This module is responsible for visualising the data using Matplotlib.
Any visualisations should be generated via functions in this module.
"""

import matplotlib.pyplot as plt

def plot_reviews_per_park(review_counts):
    """Plots a pie chart showing reviews per park."""
    labels = list(review_counts.keys())
    sizes = list(review_counts.values())
    
    plt.figure(figsize=(8, 6))
    plt.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=140)
    plt.title('Total Reviews per Disneyland Park')
    plt.axis('equal')
    plt.show()

def plot_top_countries(country_data, park_name):
    """Plots a bar chart of the top 10 countries by average rating."""
    countries = [item[0] for item in country_data]
    ratings = [item[1] for item in country_data]
    
    plt.figure(figsize=(10, 6))
    plt.bar(countries, ratings, color='skyblue')
    plt.title(f'Top 10 Countries by Average Rating - {park_name}')
    plt.xlabel('Country')
    plt.ylabel('Average Rating')
    plt.xticks(rotation=45, ha='right')
    plt.ylim(0, 5.5)
    plt.tight_layout()
    plt.show()

def plot_average_ratings_by_month(monthly_data, park_name):
    """Plots a bar chart of average ratings for each month."""
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    ratings = monthly_data
    
    plt.figure(figsize=(10, 6))
    plt.bar(months, ratings, color='lightgreen')
    plt.title(f'Average Rating by Month - {park_name}')
    plt.xlabel('Month')
    plt.ylabel('Average Rating')
    plt.ylim(0, 5.5)
    plt.show()