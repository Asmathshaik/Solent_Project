import process
import tui

def main():
    # 1. Display title
    tui.display_title()
    
    # 2. Load data
    filepath = "data/disneyland_reviews.csv"
    reviews = process.load_data(filepath)
    
    if not reviews:
        return
        
    # 3. Display count
    count = process.get_review_count(reviews)
    tui.display_review_count(count)
    
    # 4. Menu loop
    while True:
        choice = tui.display_main_menu()
        
        if choice == '0':
            print("Thank you for using the system. Goodbye!")
            break
        elif choice == '1':
            print("\n--- Section B: Review Analysis ---")
            park = tui.get_park_choice()
            
            park_reviews = process.get_reviews_by_park(reviews, park)
            tui.display_reviews(park_reviews)
            
            country = tui.get_country_choice()
            count = process.count_reviews_by_country(reviews, park, country)
            tui.display_count_result(count, park, country)
            
            year = tui.get_year_choice()
            avg = process.get_average_rating_by_year(reviews, park, year)
            tui.display_average_rating(avg, park, year)
            
        elif choice == '2':
            print("Section C is not implemented yet.")
        elif choice == '3':
            print("Section D is not implemented yet.")

if __name__ == "__main__":
    main()