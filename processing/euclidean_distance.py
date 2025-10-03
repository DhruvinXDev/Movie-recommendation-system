"""
euclidean_distance.py
A standalone implementation of Euclidean distance for a movie recommendation system.
Compares movies based on genre, year of release, and rating.
"""
import math
import csv
from typing import List, Dict

def encode_genre(genre: str, genre_list: List[str]) -> int:
    """Encodes genre as an integer index from a list of genres."""
    return genre_list.index(genre) if genre in genre_list else -1

def euclidean_distance(movie1: Dict, movie2: Dict, genre_list: List[str]) -> float:
    """
    Calculates Euclidean distance between two movies based on genre, year, and rating.
    movie1, movie2: dicts with keys 'genre', 'year', 'rating'
    genre_list: list of all possible genres
    """
    g1 = encode_genre(movie1['genre'], genre_list)
    g2 = encode_genre(movie2['genre'], genre_list)
    y1 = movie1['year']
    y2 = movie2['year']
    r1 = movie1['rating']
    r2 = movie2['rating']
    # Normalize values for fair comparison
    genre_diff = (g1 - g2) / max(1, len(genre_list) - 1)
    year_diff = (y1 - y2) / 100.0  # assuming years are within a 100-year range
    rating_diff = (r1 - r2) / 10.0 # assuming ratings are out of 10
    return math.sqrt(genre_diff**2 + year_diff**2 + rating_diff**2)

def load_movies_from_csv(csv_path: str) -> list:
    """Loads movies from a CSV file and returns a list of dicts with genre, year, and rating."""
    movies = []
    with open(csv_path, newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            # Adjust column names as per your CSV structure
            movie = {
                'title': row.get('title', ''),
                'genre': row.get('genres', ''),
                'year': int(row.get('release_date', '0')[:4]) if row.get('release_date') else 0,
                'rating': float(row.get('vote_average', '0'))
            }
            movies.append(movie)
    return movies

# Example usage
if __name__ == "__main__":
    csv_path = "../Files/tmdb_5000_movies.csv"  # Updated path to CSV file
    movies = load_movies_from_csv(csv_path)
    print(f"Loaded {len(movies)} movies from {csv_path}")
    if len(movies) < 2:
        print("Not enough movies to compare.")
    else:
        movie_name = input("Enter a movie name: ").strip()
        selected_movie = None
        for row in movies:
            if row.get('title', '').lower() == movie_name.lower():
                selected_movie = row
                break
        if not selected_movie:
            print(f"Movie '{movie_name}' not found in dataset.")
        else:
            genre_list = list({m['genre'] for m in movies})
            # Calculate distances to all other movies
            distances = []
            for m in movies:
                if m is selected_movie:
                    continue
                dist = euclidean_distance(selected_movie, m, genre_list)
                distances.append((dist, m))
            # Sort by distance and get top 10 recommendations
            top_10 = sorted(distances, key=lambda x: x[0])[:10]
            print(f"Top 10 recommended movies similar to '{movie_name}':")
            for i, (dist, movie) in enumerate(top_10, 1):
                print(f"{i}. {movie.get('title', 'Unknown')} (distance: {dist:.4f})")
