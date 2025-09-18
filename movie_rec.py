import pandas as pd 
import numpy as np 
import seaborn as sns
import matplotlib.pyplot as plt
import difflib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load dataset
df = pd.read_csv("movies.csv")

# Select features
selected_features = ["genres", "keywords", "tagline", "cast", "director"]
for feature in selected_features:
    df[feature] = df[feature].fillna('')

# Combine features
combined_features = df['genres'] + " " + df['keywords'] + " " + df['tagline'] + " " + df['cast'] + " " + df['director']

# Convert text to feature vectors
vectorizer = TfidfVectorizer()
feature_vectors = vectorizer.fit_transform(combined_features)

# Compute similarity
similarity = cosine_similarity(feature_vectors)

# Take user input
movie_name = input("Enter your favorite movie name : ").lower().strip()

# Match with dataset titles
list_of_all_titles = df.title.str.lower().to_list()
closest_match = difflib.get_close_matches(movie_name, list_of_all_titles)[0]

# Find index
index_of_the_movie = df[df.title.str.lower() == closest_match].index[0]

# Get similarity scores
similarity_score = list(enumerate(similarity[index_of_the_movie]))
sorted_similar_movies = sorted(similarity_score, key=lambda x: x[1], reverse=True)

# Print recommendations
print(f"\nMovies suggested for you based on '{df.title[index_of_the_movie]}' :\n")

i = 1
for movie in sorted_similar_movies:
    index = movie[0]
    title_from_index = df.title[index]
    if i < 30:
        print(i, '.', title_from_index)
        i += 1
