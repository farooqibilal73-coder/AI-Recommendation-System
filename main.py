print("=" * 50)
print("      AI Recommendation System")
print("=" * 50)
print("Welcome!")
print("This program recommends movies based on your interests.")
print("=" * 50)
# AI Recommendation System

while True:

    print("\n==========================================")
    print("      AI MOVIE RECOMMENDATION SYSTEM")
    print("==========================================")
    print("Choose your favorite movie genre:")
    print("1. Action")
    print("2. Comedy")
    print("3. Horror")
    print("4. Sci-Fi")
    print("5. Romance")
    print("6. Exit")

    choice = input("\nEnter your choice (1-6): ")

    if choice == "1":
        print("\nRecommended Action Movies:")
        print("- John Wick")
        print("- Mad Max: Fury Road")
        print("- Avengers: Endgame")
        print("- Mission Impossible")
        print("- The Dark Knight")

    elif choice == "2":
        print("\nRecommended Comedy Movies:")
        print("- The Mask")
        print("- Home Alone")
        print("- Mr. Bean's Holiday")
        print("- Jumanji")
        print("- Free Guy")

    elif choice == "3":
        print("\nRecommended Horror Movies:")
        print("- The Conjuring")
        print("- Insidious")
        print("- IT")
        print("- The Nun")
        print("- Annabelle")

    elif choice == "4":
        print("\nRecommended Sci-Fi Movies:")
        print("- Interstellar")
        print("- Inception")
        print("- Avatar")
        print("- The Martian")
        print("- Gravity")

    elif choice == "5":
        print("\nRecommended Romance Movies:")
        print("- Titanic")
        print("- Me Before You")
        print("- The Notebook")
        print("- La La Land")
        print("- A Walk to Remember")

    elif choice == "6":
        print("\nThank you for using the AI Recommendation System.")
        print("Goodbye!")
        break

    else:
        print("\nInvalid choice! Please enter a number between 1 and 6.")

    input("\nPress Enter to return to the main menu...")