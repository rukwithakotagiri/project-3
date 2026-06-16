import streamlit as st

# -----------------------------
# Sample Dataset (Movies)
# -----------------------------
movies = [
    {"title": "Inception", "genre": ["Sci-Fi", "Action"], "rating": 9},
    {"title": "Titanic", "genre": ["Romance", "Drama"], "rating": 8},
    {"title": "The Avengers", "genre": ["Action", "Adventure"], "rating": 8},
    {"title": "Interstellar", "genre": ["Sci-Fi", "Drama"], "rating": 9},
    {"title": "The Notebook", "genre": ["Romance", "Drama"], "rating": 7},
    {"title": "Joker", "genre": ["Drama", "Crime"], "rating": 8},
    {"title": "Spider-Man", "genre": ["Action", "Adventure"], "rating": 8},
    {"title": "Frozen", "genre": ["Animation", "Family"], "rating": 7},
    {"title": "Coco", "genre": ["Animation", "Family"], "rating": 9},
    {"title": "The Dark Knight", "genre": ["Action", "Crime"], "rating": 10},
]

# -----------------------------
# Recommendation Function
# -----------------------------
def recommend_movies(selected_genres, min_rating):
    recommendations = []

    for movie in movies:
        # Check genre match
        genre_match = any(g in movie["genre"] for g in selected_genres)

        # Check rating match
        rating_match = movie["rating"] >= min_rating

        if genre_match and rating_match:
            recommendations.append(movie)

    return recommendations

# -----------------------------
# Streamlit UI
# -----------------------------
st.title("🎬 AI Movie Recommendation System")

st.write("Select your preferences and get recommendations!")

# Genre selection
all_genres = sorted(list({g for movie in movies for g in movie["genre"]}))
selected_genres = st.multiselect("Choose your favorite genres:", all_genres)

# Rating selection
min_rating = st.slider("Minimum rating:", 1, 10, 7)

# Button
if st.button("Get Recommendations"):
    if not selected_genres:
        st.warning("Please select at least one genre!")
    else:
        results = recommend_movies(selected_genres, min_rating)

        if results:
            st.success(f"Found {len(results)} recommendations:")
            for movie in results:
                st.write(f"🎥 {movie['title']} | Genre: {', '.join(movie['genre'])} | Rating: {movie['rating']}")
        else:
            st.error("No matching movies found. Try different preferences!")

# -----------------------------
# Footer
# -----------------------------
st.write("---")
st.write("Built using Streamlit | Simple AI Logic (Pattern Matching)")