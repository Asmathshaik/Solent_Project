"""
This module is responsible for the overall program flow. It controls how the user interacts with the
program and how the program behaves. It uses the other modules to interact with the user, carry out
processing, and for visualising information.

Note:   any user input/output should be done in the module 'tui'
        any processing should be done in the module 'process'
        any visualisation should be done in the module 'visual'
"""
import process
import tui

def main():
    # 1. Display title
    tui.display_title()
    
    # 2. Load data
    filepath = "data/disneyland_reviews.csv"
    reviews = process.load_data(filepath)
    
    if not reviews:
        return # Stop if the file wasn't loaded
        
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
            print("Section B is not implemented yet.")
        elif choice == '2':
            print("Section C is not implemented yet.")
        elif choice == '3':
            print("Section D is not implemented yet.")

if __name__ == "__main__":
    main()


