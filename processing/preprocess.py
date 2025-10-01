import string
import pickle
import pandas as pd
import ast
import requests
import nltk
from nltk.corpus import stopwords
from nltk.stem.porter import PorterStemmer
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import streamlit as st
nltk.download('stopwords')

# Object for PorterStemmer
ps = PorterStemmer()

# Ensure stopwords are downloaded once at runtime
try:
    stop_words = set(stopwords.words('english'))
except LookupError:
    nltk.download('stopwords')
    stop_words = set(stopwords.words('english'))


def get_genres(obj):
    lista = ast.literal_eval(obj)
    return [i['name'] for i in lista]


def get_cast(obj):
    a = ast.literal_eval(obj)
    return [a[i]['name'] for i in range(min(10, len(a)))]


def get_crew(obj):
    l1 = []
    for i in ast.literal_eval(obj):
        if i['job'] == 'Director':
            l1.append(i['name'])
            break
    return l1


def read_csv_to_df():
    # Reading CSV files
    credit_ = pd.read_csv(r'Files/tmdb_5000_credits.csv')
    movies = pd.read_csv(r'Files/tmdb_5000_movies.csv')

    # Merge dataframes
    movies = movies.merge(credit_, on='title')
    movies2 = movies.copy()
    movies2.drop(['homepage', 'tagline'], axis=1, inplace=True)
    movies2 = movies2[['movie_id', 'title', 'budget', 'overview', 'popularity', 'release_date', 'revenue', 'runtime',
                       'spoken_languages', 'status', 'vote_average', 'vote_count']]

    # Extract relevant features
    movies = movies[['movie_id', 'title', 'overview', 'genres', 'keywords', 'cast', 'crew', 'production_companies',
                     'release_date']]
    movies.dropna(inplace=True)

    # Convert JSON strings to lists
    movies['genres'] = movies['genres'].apply(get_genres)
    movies['keywords'] = movies['keywords'].apply(get_genres)
    movies['top_cast'] = movies['cast'].apply(get_cast)
    movies['director'] = movies['crew'].apply(get_crew)
    movies['prduction_comp'] = movies['production_companies'].apply(get_genres)

    # Remove spaces from words
    movies['overview'] = movies['overview'].apply(lambda x: x.split())
    movies['genres'] = movies['genres'].apply(lambda x: [i.replace(" ", "") for i in x])
    movies['keywords'] = movies['keywords'].apply(lambda x: [i.replace(" ", "") for i in x])
    movies['tcast'] = movies['top_cast'].apply(lambda x: [i.replace(" ", "") for i in x])
    movies['tcrew'] = movies['director'].apply(lambda x: [i.replace(" ", "") for i in x])
    movies['tprduction_comp'] = movies['prduction_comp'].apply(lambda x: [i.replace(" ", "") for i in x])

    # Create tags for analysis
    movies['tags'] = movies['overview'] + movies['genres'] + movies['keywords'] + movies['tcast'] + movies['tcrew']

    # Create new dataframe for analysis
    new_df = movies[['movie_id', 'title', 'tags', 'genres', 'keywords', 'tcast', 'tcrew', 'tprduction_comp']]
    new_df['genres'] = new_df['genres'].apply(lambda x: " ".join(x))
    new_df['tcast'] = new_df['tcast'].apply(lambda x: " ".join(x))
    new_df['tprduction_comp'] = new_df['tprduction_comp'].apply(lambda x: " ".join(x))
    new_df['tcast'] = new_df['tcast'].apply(lambda x: x.lower())
    new_df['genres'] = new_df['genres'].apply(lambda x: x.lower())
    new_df['tprduction_comp'] = new_df['tprduction_comp'].apply(lambda x: x.lower())

    # Apply stemming and stopword removal
    new_df['tags'] = new_df['tags'].apply(stemming_stopwords)
    new_df['keywords'] = new_df['keywords'].apply(stemming_stopwords)

    return movies, new_df, movies2


def stemming_stopwords(li):
    ans = [ps.stem(i) for i in li]

    # Removing stopwords
    filtered_sentence = [w.lower() for w in ans if w.lower() not in stop_words]

    # Combine to string and remove short words
    str_ = ' '.join([i for i in filtered_sentence if len(i) > 2])

    # Remove punctuations
    str_ = str_.translate(str_.maketrans('', '', string.punctuation))
    return str_


def fetch_posters(movie_id):
    response = requests.get(
        f'https://api.themoviedb.org/3/movie/{movie_id}?api_key=6177b4297dff132d300422e0343471fb')
    data = response.json()
    try:
        return "https://image.tmdb.org/t/p/w780/" + data['poster_path']
    except:
        return "https://media.istockphoto.com/vectors/error-icon-vector-illustration-vector-id922024224?k=6&m" \
               "=922024224&s=612x612&w=0&h=LXl8Ul7bria6auAXKIjlvb6hRHkAodTqyqBeA6K7R54="


def recommend(new_df, movie, pickle_file_path):
    with open(pickle_file_path, 'rb') as pickle_file:
        similarity_tags = pickle.load(pickle_file)

    movie_idx = new_df[new_df['title'] == movie].index[0]
    movie_list = sorted(list(enumerate(similarity_tags[movie_idx])), reverse=True, key=lambda x: x[1])[1:26]

    rec_movie_list = [new_df.iloc[i[0]]['title'] for i in movie_list]
    rec_poster_list = [fetch_posters(new_df.iloc[i[0]]['movie_id']) for i in movie_list]

    return rec_movie_list, rec_poster_list


def vectorise(new_df, col_name):
    cv = CountVectorizer(max_features=5000, stop_words='english')
    vec_tags = cv.fit_transform(new_df[col_name]).toarray()
    sim_bt = cosine_similarity(vec_tags)
    return sim_bt


def fetch_person_details(id_):
    data = requests.get(f'https://api.themoviedb.org/3/person/{id_}?api_key=6177b4297dff132d300422e0343471fb').json()
    try:
        url = 'https://image.tmdb.org/t/p/w220_and_h330_face' + data['profile_path']
        biography = data['biography'] if data['biography'] else " "
    except:
        url = "https://media.istockphoto.com/vectors/error-icon-vector-illustration-vector-id922024224?k=6&m" \
              "=922024224&s=612x612&w=0&h=LXl8Ul7bria6auAXKIjlvb6hRHkAodTqyqBeA6K7R54="
        biography = ""
    return url, biography


def get_details(selected_movie_name):
    # Load pickle files
    with open(r'Files/movies_dict.pkl', 'rb') as f:
        loaded_dict = pickle.load(f)
    movies = pd.DataFrame.from_dict(loaded_dict)

    with open(r'Files/movies2_dict.pkl', 'rb') as f:
        loaded_dict_2 = pickle.load(f)
    movies2 = pd.DataFrame.from_dict(loaded_dict_2)

    # Extract movie info
    a = movies2[movies2['title'] == selected_movie_name].iloc[0]
    b = movies[movies['title'] == selected_movie_name].iloc[0]

    budget = a['budget']
    overview = a['overview']
    release_date = a['release_date']
    revenue = a['revenue']
    runtime = a['runtime']
    available_lang = [lang['name'] for lang in ast.literal_eval(a['spoken_languages'])]
    vote_rating = a['vote_average']
    vote_count = a['vote_count']
    movie_id = a['movie_id']
    cast = b['tcast']
    director = b['tcrew']
    genres = b['genres']
    this_poster = fetch_posters(movie_id)

    # Safely handle tcast: only use ast.literal_eval if it's a string
    tcast = b['tcast']
    if isinstance(tcast, str):
        try:
            tcast_list = ast.literal_eval(tcast)
        except Exception:
            tcast_list = []
    else:
        tcast_list = tcast if isinstance(tcast, list) else []
    cast_id = [i['id'] for i in tcast_list] if tcast_list and isinstance(tcast_list[0], dict) and 'id' in tcast_list[0] else []

    info = [this_poster, budget, genres, overview, release_date, revenue, runtime, available_lang, vote_rating,
            vote_count, movie_id, cast, director, available_lang, cast_id]

    return info
