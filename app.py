import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import ast


# -----------------------------
# Custom CSS Styling
# -----------------------------
st.markdown("""
<style>
.main {
    background-color: #0e1117;
}
h1, h2, h3 {
    color: #ffffff;
}
.card {
    background-color: #1c1f26;
    padding: 20px;
    border-radius: 15px;
    box-shadow: 0px 4px 10px rgba(0,0,0,0.5);
    text-align: center;
}
.metric {
    font-size: 28px;
    font-weight: bold;
    color: #00d4ff;
}
.label {
    font-size: 14px;
    color: #aaaaaa;
}
</style>
""", unsafe_allow_html=True)


st.set_page_config(page_title="Movie Dashboard", layout="wide")

# -----------------------------
# Load Data
# -----------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("tmdb_5000_movies.csv")

    # Clean
    df['release_date'] = pd.to_datetime(df['release_date'], errors='coerce')
    df['year'] = df['release_date'].dt.year

    # Extract genres
    def extract_genres(text):
        try:
            return [i['name'] for i in ast.literal_eval(text)]
        except:
            return []

    df['genres'] = df['genres'].apply(extract_genres)
    df['main_genre'] = df['genres'].apply(lambda x: x[0] if x else "Unknown")

    df = df.dropna(subset=['year'])

    return df

df = load_data()

# -----------------------------
# Sidebar Filters
# -----------------------------
st.sidebar.title("Filters")

year_range = st.sidebar.slider(
    "Select Year Range",
    int(df['year'].min()),
    int(df['year'].max()),
    (2000, 2015)
)

genre_list = ["All"] + sorted(df['main_genre'].unique())
selected_genre = st.sidebar.selectbox("Select Genre", genre_list)

# Apply filters
filtered_df = df[
    (df['year'] >= year_range[0]) &
    (df['year'] <= year_range[1])
]

if selected_genre != "All":
    filtered_df = filtered_df[filtered_df['main_genre'] == selected_genre]

# -----------------------------
# Title
# -----------------------------
st.title("🎬 Movie Analytics Dashboard (TMDB)")

# -----------------------------
# KPI Section
# -----------------------------

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(f"""
    <div class="card">
        <div class="metric">{len(filtered_df)}</div>
        <div class="label">Total Movies</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="card">
        <div class="metric">{round(filtered_df['vote_average'].mean(),2)}</div>
        <div class="label">Avg Rating</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="card">
        <div class="metric">{round(filtered_df['popularity'].mean(),2)}</div>
        <div class="label">Avg Popularity</div>
    </div>
    """, unsafe_allow_html=True)
# -----------------------------
# Charts
# -----------------------------
st.subheader("📊 Analysis")

col1, col2 = st.columns(2)

# Ratings Distribution
with col1:
    st.write("### Ratings Distribution")
    fig, ax = plt.subplots()
    sns.histplot(filtered_df['vote_average'], bins=20, ax=ax)
    st.pyplot(fig)

# Genre Distribution
with col2:
    st.write("### Top Genres")
    genre_counts = filtered_df['main_genre'].value_counts().head(10)
    fig, ax = plt.subplots()
    genre_counts.plot(kind='bar', ax=ax)
    st.pyplot(fig)

# -----------------------------
# More Charts
# -----------------------------
col3, col4 = st.columns(2)

# Popularity vs Rating
with col3:
    st.write("### Popularity vs Rating")
    fig, ax = plt.subplots()
    sns.scatterplot(x='popularity', y='vote_average', data=filtered_df, ax=ax)
    st.pyplot(fig)

# Movies per Year
with col4:
    st.write("### Movies per Year")
    movies_per_year = filtered_df['year'].value_counts().sort_index()
    fig, ax = plt.subplots()
    movies_per_year.plot(ax=ax)
    st.pyplot(fig)

# -----------------------------
# Budget vs Revenue
# -----------------------------
st.write("### 💰 Budget vs Revenue")
fig, ax = plt.subplots()
sns.scatterplot(x='budget', y='revenue', data=filtered_df, ax=ax)
st.pyplot(fig)

# -----------------------------
# Insights Section
# -----------------------------
st.subheader("🧠 Key Insights")

st.write(f"""
- Most movies fall in rating range **5–7**
- Top genre in selected range: **{filtered_df['main_genre'].mode()[0]}**
- Popularity and rating show weak correlation
- Higher budget generally leads to higher revenue
""")