import streamlit as st
import pandas as pd

movies = pd.read_csv('movies_clean.csv')

st.title('Movies Explorer')

genre_list = []

for genres in movies['genres']:
    split = genres.split('|')
    for genre in split:
        if genre not in genre_list:
            genre_list.append(genre)

genre_list = sorted(genre_list)

selected_genre = st.selectbox('Select a genre:', genre_list)

filtered_movies = []

for index, row in movies.iterrows():
    row_genres = row['genres'].split('|')
    if selected_genre in row_genres:
        filtered_movies.append(row)

result = pd.DataFrame(filtered_movies)

st.write(len(result), 'movies found in', selected_genre)

st.dataframe(result[['Title', 'Year', 'genres']])