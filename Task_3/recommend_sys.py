# ==============================================================================
# Task 3: Content-Based Movie Recommendation System in Python
# ==============================================================================
# File: recommend_sys.py
# Description: A beginner-friendly content-based recommendation system that uses
# basic Python data structures (dictionaries, sets, and lists) to calculate
# genre overlap between movies and recommend the top 3 similar titles.
# ==============================================================================

# ------------------------------------------------------------------------------
# MOVIE CATALOG DATASET
# ------------------------------------------------------------------------------
# A dictionary where each key is a movie title (string) and each value is a
# set of genres associated with that movie.
# ------------------------------------------------------------------------------
MOVIE_CATALOG = {
    "Inception": {"Sci-Fi", "Action", "Thriller", "Adventure"},
    "Interstellar": {"Sci-Fi", "Drama", "Adventure"},
    "The Dark Knight": {"Action", "Crime", "Drama", "Thriller"},
    "The Matrix": {"Sci-Fi", "Action"},
    "Avatar": {"Sci-Fi", "Action", "Adventure", "Fantasy"},
    "Avengers: Endgame": {"Action", "Adventure", "Sci-Fi"},
    "Titanic": {"Romance", "Drama"},
    "The Notebook": {"Romance", "Drama"},
    "The Conjuring": {"Horror", "Thriller", "Mystery"},
    "Get Out": {"Horror", "Mystery", "Thriller"},
    "Superbad": {"Comedy"},
    "The Hangover": {"Comedy"},
    "Gladiator": {"Action", "Drama", "Adventure"},
    "Pulp Fiction": {"Crime", "Drama"},
    "Jurassic Park": {"Sci-Fi", "Adventure", "Action"}
}


def display_catalog(catalog):
    """
    Prints all available movies in the catalog formatted nicely.
    """
    print("\n" + "=" * 60)
    print("                 AVAILABLE MOVIE CATALOG")
    print("=" * 60)
    for idx, (title, genres) in enumerate(catalog.items(), 1):
        genre_list = ", ".join(sorted(genres))
        print(f" {idx:2d}. {title:<20} -> Genres: [{genre_list}]")
    print("=" * 60)


def match_movie_title(user_input, catalog):
    """
    Performs case-insensitive matching between user input and dataset titles.
    
    Parameters:
        user_input (str): Title entered by the user.
        catalog (dict): The movie catalog dictionary.
        
    Returns:
        str or None: The exact matching movie title string, or None if not found.
    """
    cleaned_input = user_input.lower().strip()
    
    for title in catalog:
        if title.lower() == cleaned_input:
            return title
            
    # Partial search fallback: Check if input is a substring of any movie title
    for title in catalog:
        if cleaned_input in title.lower():
            return title
            
    return None


def get_recommendations(target_movie, catalog, top_n=3):
    """
    Calculates genre overlap similarity between the target movie and all other
    movies in the catalog, returning the top N most similar recommendations.

    Parameters:
        target_movie (str): Exact title of the selected movie.
        catalog (dict): Dictionary mapping movie titles to sets of genres.
        top_n (int): Number of recommended movies to return (default is 3).

    Returns:
        list of tuples: List containing (movie_title, overlap_count, shared_genres, similarity_percent)
    """
    target_genres = catalog[target_movie]
    similarity_scores = []

    # Loop through every candidate movie in the catalog
    for candidate_title, candidate_genres in catalog.items():
        # Skip comparing the movie with itself
        if candidate_title == target_movie:
            continue

        # Find the intersection (shared genres) between target and candidate sets
        shared_genres = target_genres.intersection(candidate_genres)
        overlap_count = len(shared_genres)

        # Skip movies that share zero genres
        if overlap_count == 0:
            continue

        # Find the union (total unique combined genres) to compute Jaccard Similarity index
        total_unique_genres = target_genres.union(candidate_genres)
        similarity_percentage = (overlap_count / len(total_unique_genres)) * 100

        # Store metadata tuple for sorting
        similarity_scores.append((
            candidate_title,
            overlap_count,
            shared_genres,
            similarity_percentage
        ))

    # Sort candidates by:
    # 1. Overlap count (descending)
    # 2. Similarity percentage (descending for tie-breaking)
    similarity_scores.sort(key=lambda item: (item[1], item[3]), reverse=True)

    # Return top N recommendations
    return similarity_scores[:top_n]


def main():
    """
    Main interactive loop for the recommendation system.
    """
    print("=" * 65)
    print("      CONTENT-BASED MOVIE RECOMMENDATION SYSTEM")
    print("=" * 65)
    print("Welcome! This system calculates genre overlaps using Python sets")
    print("and dictionaries to recommend movies similar to your favorite choice.")
    
    # Display catalog on startup
    display_catalog(MOVIE_CATALOG)

    while True:
        # Prompt user for input
        user_choice = input("\nEnter a movie title (or 'catalog' to list movies, 'exit' to quit): ").strip()

        # Handle exit request
        if user_choice.lower() in ["exit", "quit", "bye"]:
            print("\nThank you for using the Recommendation System! Goodbye! 👋")
            break

        # Handle request to re-display catalog
        if user_choice.lower() == "catalog":
            display_catalog(MOVIE_CATALOG)
            continue

        # Check for empty input
        if not user_choice:
            print("⚠️ Please enter a movie title.")
            continue

        # Match user input with catalog titles
        matched_title = match_movie_title(user_choice, MOVIE_CATALOG)

        if not matched_title:
            print(f"❌ Sorry, '{user_choice}' was not found in the catalog.")
            print("   Type 'catalog' to view available movie titles.")
            continue

        # Display selected movie details
        target_genres = MOVIE_CATALOG[matched_title]
        print("\n" + "-" * 65)
        print(f"🎯 Selected Movie : '{matched_title}'")
        print(f"🏷️  Movie Genres  : {', '.join(sorted(target_genres))}")
        print("-" * 65)

        # Get top 3 recommendations
        recommendations = get_recommendations(matched_title, MOVIE_CATALOG, top_n=3)

        if not recommendations:
            print("⚠️ No similar movies found with overlapping genres in the catalog.")
        else:
            print(f"🌟 TOP 3 RECOMMENDATIONS FOR FANS OF '{matched_title}':\n")
            for rank, (rec_title, count, shared, percent) in enumerate(recommendations, 1):
                shared_str = ", ".join(sorted(shared))
                all_genres_str = ", ".join(sorted(MOVIE_CATALOG[rec_title]))
                print(f"  {rank}. 🎬 {rec_title}")
                print(f"     • Shared Genres  : [{shared_str}] ({count} matching)")
                print(f"     • All Genres     : [{all_genres_str}]")
                print(f"     • Genre Match    : {percent:.1f}%\n")
        print("-" * 65)


# Standard Python entry point check
if __name__ == "__main__":
    main()
