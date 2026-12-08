import process
import tui
import visual
import export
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
            # Section C Charts Menu
            while True:
                chart_choice = tui.display_charts_menu()
                
                if chart_choice == '0':
                    break
                elif chart_choice == '1':
                    counts = process.get_review_counts_per_park(reviews)
                    visual.plot_reviews_per_park(counts)
                elif chart_choice == '2':
                    park = tui.get_park_choice()
                    country_data = process.get_top_countries_by_rating(reviews, park)
                    visual.plot_top_countries(country_data, park)
                elif chart_choice == '3':
                    park = tui.get_park_choice()
                    monthly_data = process.get_average_ratings_by_month(reviews, park)
                    visual.plot_average_ratings_by_month(monthly_data, park)
                    
        elif choice == '3':
            print("\n--- Section D: Advanced Features ---")
            print("Calculating average ratings for all locations...")
            
            # 13. Get averages for all locations
            location_averages = process.get_all_location_averages(reviews)
            print(f"Found data for {len(location_averages)} different locations.")
            
            # 14. OOP Export Feature
            exporter = export.DataExporter("location_averages")
            
            export_choice = tui.display_export_menu()
            
            if export_choice == '1':
                msg = exporter.export_to_txt(location_averages)
                tui.display_export_result(msg)
            elif export_choice == '2':
                msg = exporter.export_to_csv(location_averages)
                tui.display_export_result(msg)
            elif export_choice == '3':
                msg = exporter.export_to_json(location_averages)
                tui.display_export_result(msg)
            elif export_choice == '0':
                print("Export cancelled.")

if __name__ == "__main__":
    main()