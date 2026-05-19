import random

# =========================
# MOVIE DATABASE
# =========================

movies = {
    "Action": {
        "Avengers": 9.2,
        "Batman": 8.8,
        "Bahubali": 9.0,
        "KGF": 8.7,
        "RRR": 9.1
    },

    "Science Fiction": {
        "Interstellar": 9.5,
        "Inception": 9.3,
        "Avatar": 8.9,
        "Dune": 8.8,
        "The Martian": 8.7
    },

    "Romance": {
        "Titanic": 9.0,
        "The Notebook": 8.5,
        "La La Land": 8.6,
        "Me Before You": 8.4
    },

    "Comedy": {
        "Jumanji": 8.2,
        "Home Alone": 8.9,
        "Mr Bean": 8.7,
        "Rush Hour": 8.5
    }
}

watchlist = []

# =========================
# FUNCTIONS
# =========================

def show_categories():
    print("\n🎬 Available Categories")
    print("-" * 30)

    for category in movies:
        print("👉", category)

def show_movies(category):
    print(f"\n📂 Movies in {category}")
    print("-" * 30)

    for movie, rating in movies[category].items():
        print(f"⭐ {movie}  | Rating: {rating}")

def recommend_movie(category, favorite_movie):

    movie_list = list(movies[category].keys())

    if favorite_movie in movie_list:

        recommendations = []

        for movie in movie_list:
            if movie != favorite_movie:
                recommendations.append(movie)

        random.shuffle(recommendations)

        print("\n🤖 AI Recommended Movies")
        print("-" * 30)

        for movie in recommendations[:3]:
            rating = movies[category][movie]
            print(f"🎥 {movie} | ⭐ {rating}")

    else:
        print("\n❌ Movie not found!")

def search_movie(movie_name):

    found = False

    for category in movies:

        for movie, rating in movies[category].items():

            if movie.lower() == movie_name.lower():

                print("\n✅ Movie Found")
                print("-" * 30)
                print(f"🎬 Movie: {movie}")
                print(f"📂 Category: {category}")
                print(f"⭐ Rating: {rating}")

                found = True

    if not found:
        print("\n❌ Movie not available in database.")

def trending_movies():

    all_movies = []

    for category in movies:
        for movie in movies[category]:
            all_movies.append(movie)

    random_movies = random.sample(all_movies, 3)

    print("\n🔥 Trending Movies")
    print("-" * 30)

    for movie in random_movies:
        print("🎥", movie)

def add_to_watchlist(movie):

    watchlist.append(movie)

    print(f"\n✅ {movie} added to watchlist.")

def show_watchlist():

    print("\n📌 Your Watchlist")
    print("-" * 30)

    if len(watchlist) == 0:
        print("No movies added yet.")

    else:
        for movie in watchlist:
            print("🎬", movie)

# =========================
# MAIN PROGRAM
# =========================

print("=" * 45)
print("     AI MOVIE RECOMMENDATION SYSTEM")
print("=" * 45)

while True:

    print("""
1. Show Categories
2. Show Movies
3. Get Recommendations
4. Search Movie
5. Trending Movies
6. Add to Watchlist
7. Show Watchlist
8. Exit
""")

    choice = input("Enter your choice: ")

    # Show Categories
    if choice == "1":
        show_categories()

    # Show Movies
    elif choice == "2":

        category = input("Enter category name: ")

        if category in movies:
            show_movies(category)
        else:
            print("❌ Invalid category.")

    # Recommendations
    elif choice == "3":

        category = input("Enter category name: ")

        if category in movies:

            show_movies(category)

            fav_movie = input("\nEnter your favorite movie: ")

            recommend_movie(category, fav_movie)

        else:
            print("❌ Invalid category.")

    # Search Movie
    elif choice == "4":

        movie_name = input("Enter movie name to search: ")

        search_movie(movie_name)

    # Trending Movies
    elif choice == "5":

        trending_movies()

    # Add Watchlist
    elif choice == "6":

        movie = input("Enter movie name: ")

        add_to_watchlist(movie)

    # Show Watchlist
    elif choice == "7":

        show_watchlist()

    # Exit
    elif choice == "8":

        print("\n👋 Thank you for using AI Recommendation System!")
        break

    else:
        print("\n❌ Invalid choice. Try again.")