import streamlit as st
import pickle
import pandas as pd

# -------------------------
# PAGE CONFIG
# -------------------------
st.set_page_config(
    page_title="Movie Recommendation System",
    page_icon="🎬",
    layout="wide"
)

# -------------------------
# LOAD FILES
# -------------------------
movies = pickle.load(open("movies.pkl", "rb"))
similarity = pickle.load(open("similarity.pkl", "rb"))

# -------------------------
# RECOMMEND FUNCTION
# -------------------------
def recommend(movie):

    movie_index = movies[movies['title'] == movie].index[0]

    distances = similarity[movie_index]

    movie_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:11]

    recommended_movies = []

    for i in movie_list:
        recommended_movies.append(
            (
                movies.iloc[i[0]].title,
                round(i[1] * 100, 2)
            )
        )

    return recommended_movies


# -------------------------
# CUSTOM CSS
# -------------------------
st.markdown("""
<style>

.main {
    background-color: #0E1117;
}

.title {
    text-align:center;
    font-size:55px;
    font-weight:bold;
    color:#FF4B4B;
}

.subtitle{
    text-align:center;
    font-size:20px;
    color:white;
    margin-bottom:30px;
}

.movie-card{
    background-color:#1c1f26;
    padding:20px;
    border-radius:15px;
    text-align:center;
    color:white;
    box-shadow:0px 4px 12px rgba(0,0,0,0.4);
    transition:0.3s;
}

.movie-card:hover{
    transform:scale(1.05);
}

.match{
    color:#00FF7F;
    font-weight:bold;
    font-size:18px;
}

</style>
""", unsafe_allow_html=True)

# -------------------------
# HEADER
# -------------------------
st.markdown(
    '<div class="title">🎬 Movie Recommendation System</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Discover movies similar to your favorite ones using Machine Learning</div>',
    unsafe_allow_html=True
)

st.divider()

# -------------------------
# SELECT MOVIE
# -------------------------
selected_movie = st.selectbox(
    "🔍 Search Movie",
    movies['title'].values
)

# -------------------------
# BUTTON
# -------------------------
if st.button("🎯 Recommend Movies", use_container_width=True):

    recommendations = recommend(selected_movie)

    st.success(f"Movies similar to '{selected_movie}'")

    st.write("")

    cols = st.columns(5)

    for idx, movie in enumerate(recommendations[:5]):

        with cols[idx]:

            st.markdown(
                f"""
                <div class="movie-card">
                    <h4>{movie[0]}</h4>
                    <p class="match">{movie[1]}% Match</p>
                </div>
                """,
                unsafe_allow_html=True
            )

    st.write("")
    st.write("### More Recommendations")

    cols2 = st.columns(5)

    for idx, movie in enumerate(recommendations[5:10]):

        with cols2[idx]:

            st.markdown(
                f"""
                <div class="movie-card">
                    <h4>{movie[0]}</h4>
                    <p class="match">{movie[1]}% Match</p>
                </div>
                """,
                unsafe_allow_html=True
            )

st.divider()

st.caption(
    "Built using Python • NLP • Scikit-Learn • Streamlit"
)