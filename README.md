# 🎬 Movie Recommendation System

This project is a **content-based movie recommendation system** that suggests movies similar to a user’s favorite movie using **TF-IDF Vectorization** and **Cosine Similarity**.

---

## 📂 Project Structure

├── movie_rec.py # Main script (feature extraction, similarity calculation, recommendations)
├── movies.csv # Dataset (movie metadata: genres, keywords, tagline, cast, director)
├── requirements.txt # Dependencies
└── README.md # Project documentation

---

## ⚙️ Requirements

Install dependencies using:

```bash
pip install -r requirements.txt

🚀 How to Run

Clone the repository:

git clone https://github.com/omarfoud/movie-recommendation-system.git

cd movie-recommendation-system

Download the dataset:

https://drive.google.com/file/d/1cCkwiVv4mgfl20ntgY3n4yApcWqqZQe6/view

Place movies_dataset.csv (or whatever name you give it) in the project folder.
Make sure your script’s path matches the filename.

Run the script:

python movie_rec.py

Input your favorite movie name when prompted:

Enter your favorite movie name : avatar

Output:

Console prints a list of top recommended movies based on similarity score.

🔬 Approach

Dataset:

movies.csv containing movie metadata

Columns used: genres, keywords, tagline, cast, director

Preprocessing:

Filled missing values with empty strings

Combined selected feature columns into a single string

Feature Extraction:

TF-IDF vectorization to transform text data into numerical features

Similarity Calculation:

Cosine similarity matrix between movies

Recommendation:

Returns top 30 movies most similar to the user-input movie

📊 Example Output

Movies suggested for you based on 'Avatar' :

1 . Avatar
2 . John Carter
3 . Guardians of the Galaxy
4 . The Helix... Loaded
5 . The Legend of Hercules
...

📌 Dataset Details

The dataset columns include:

index, budget, genres, homepage, id, keywords, original_language,
original_title, overview, popularity, production_companies,
production_countries, release_date, revenue, runtime, spoken_languages,
status, tagline, title, vote_average, vote_count, cast, crew, director

Dataset download link:

https://drive.google.com/file/d/1cCkwiVv4mgfl20ntgY3n4yApcWqqZQe6/view

🤝 Contribution

Contributions are welcome! Open an issue or submit a pull request to improve the project.