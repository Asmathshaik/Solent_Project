"""
TUI is short for Text-User Interface. This module is responsible for communicating with the user.
The functions in this module will display information to the user and/or retrieve a response from the user.
Each function in this module should utilise any parameters and perform user input/output.
A function may also need to format and/or structure a response e.g. return a list, tuple, etc.
Any errors or invalid inputs should be handled appropriately.
Please note that you do not need to read the data file or perform any other such processing in this module.
"""

def display_title():
    """Displays the main application title."""
    print("\n" + "=" * 50)
    print("   DISNEYLAND REVIEWS ANALYSIS SYSTEM")
    print("=" * 50)

def display_main_menu():
    """Displays the main menu and returns the user's validated choice."""
    print("\nMAIN MENU")
    print("1. View Reviews for a Park (Section B)")
    print("2. View Charts (Section C)")
    print("3. Advanced Features (Section D)")
    print("0. Exit")
    
    while True:
        choice = input("\nPlease select an option (0-3): ")
        if choice in ['0', '1', '2', '3']:
            return choice
        else:
            print("Invalid input. Please enter a number between 0 and 3.")

def display_review_count(count):
    """Displays the total number of reviews loaded."""
    print(f"\nSuccessfully loaded {count} reviews from the dataset.")

def get_park_choice():
    """Asks the user to select a park from a numbered list."""
    print("\nAvailable Parks:")
    print("1. Disneyland California")
    print("2. Disneyland Paris")
    print("3. Disneyland Hong Kong")
    
    while True:
        choice = input("Select a park (1-3): ")
        if choice == '1':
            return "Disneyland California"
        elif choice == '2':
            return "Disneyland Paris"
        elif choice == '3':
            return "Disneyland Hong Kong"
        else:
            print("Invalid input. Please enter 1, 2, or 3.")

def display_reviews(reviews):
    """Displays a list of reviews."""
    if not reviews:
        print("\nNo reviews found.")
        return
    
    print(f"\nFound {len(reviews)} reviews:")
    for r in reviews:
        print(f"- ID: {r['Review_ID']} | Rating: {r['Rating']} | Date: {r['Year_Month']} | Location: {r['Reviewer_Location']}")

def get_country_choice():
    """Asks the user for a country name."""
    return input("Enter the country name: ").strip()

def display_count_result(count, park, country):
    """Displays the count of reviews."""
    print(f"\nThere are {count} reviews for {park} from {country}.")

def get_year_choice():
    """Asks the user for a year."""
    return input("Enter the year (e.g., 2018): ").strip()

def display_average_rating(rating, park, year):
    """Displays the average rating."""
    if rating == 0.0:
        print(f"\nNo reviews found for {park} in {year}.")
    else:
        print(f"\nThe average rating for {park} in {year} is {rating:.2f}")


def display_charts_menu():
    """Displays the Section C menu and returns a valid choice."""
    print("\n--- Section C: Charts ---")
    print("1. Pie Chart: Total Reviews per Park")
    print("2. Bar Chart: Top 10 Countries by Average Rating")
    print("3. Bar Chart: Average Rating by Month")
    print("0. Back to Main Menu")
    
    while True:
        choice = input("Select a chart (0-3): ")
        if choice in ['0', '1', '2', '3']:
            return choice
        print("Invalid input. Please try again.")


def display_export_menu():
    """Displays the export format menu."""
    print("\n--- Export Options ---")
    print("1. Export to TXT")
    print("2. Export to CSV")
    print("3. Export to JSON")
    print("0. Cancel")
    
    while True:
        choice = input("Select format (0-3): ")
        if choice in ['0', '1', '2', '3']:
            return choice
        print("Invalid input.")

def display_export_result(message):
    """Displays the result of the export."""
    print(f"\n{message}")