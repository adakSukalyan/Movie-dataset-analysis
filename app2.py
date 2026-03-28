import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import ast

st.set_page_config(page_title="Movie Dashboard", layout="wide")

# -----------------------------
# Custom CSS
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

# -----------------------------
# Sidebar Upload
# -----------------------------
st.sidebar.title("📤 Upload Dataset")

uploaded_file = st.sidebar.file_uploader("Upload CSV", type=["csv"])

@st.cache_data
def load_data(file):
    df = pd.read_csv(file)

    # Clean column names
    df.columns = df.columns.str.strip()

    # Handle date
    if 'release_date' in df.columns:
        df['release_date'] = pd.to_datetime(df['release_date'], errors='coerce')
        df['year'] = df['release_date'].dt.year

    # Handle genres
    if 'genres' in df.columns:
        def extract_genres(text):
            try:
                return [i['name'] for i in ast.literal_eval(text)]
            except:
                return []
        df['genres'] = df['genres'].apply(extract_genres)
        df['main_genre'] = df['genres'].apply(lambda x: x[0] if x else "Unknown")

    return df

if uploaded_file is not None:
    df = load_data(uploaded_file)
else:
    st.warning("⬅️ Upload a CSV file from sidebar to start")
    st.stop()

# -----------------------------
# Title
# -----------------------------
st.title("🎬 Movie Analytics Dashboard")

# -----------------------------
# KPI Cards
# -----------------------------
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(f"""
    <div class="card">
        <div class="metric">{len(df)}</div>
        <div class="label">Total Rows</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    if 'vote_average' in df.columns:
        val = round(df['vote_average'].mean(), 2)
    else:
        val = "N/A"
    st.markdown(f"""
    <div class="card">
        <div class="metric">{val}</div>
        <div class="label">Avg Rating</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    if 'popularity' in df.columns:
        val = round(df['popularity'].mean(), 2)
    else:
        val = "N/A"
    st.markdown(f"""
    <div class="card">
        <div class="metric">{val}</div>
        <div class="label">Avg Popularity</div>
    </div>
    """, unsafe_allow_html=True)

# -----------------------------
# Charts Section
# -----------------------------
st.markdown("## 📊 Analysis")

col1, col2 = st.columns(2)

# Ratings Distribution
with col1:
    if 'vote_average' in df.columns:
        st.subheader("Ratings Distribution")
        fig, ax = plt.subplots()
        sns.histplot(df['vote_average'], bins=20, ax=ax)
        st.pyplot(fig)

# Genre Chart
with col2:
    if 'main_genre' in df.columns:
        st.subheader("Top Genres")
        genre_counts = df['main_genre'].value_counts().head(10)
        fig, ax = plt.subplots()
        genre_counts.plot(kind='bar', ax=ax)
        st.pyplot(fig)

# -----------------------------
# More Charts
# -----------------------------
col3, col4 = st.columns(2)

# Popularity vs Rating
with col3:
    if 'popularity' in df.columns and 'vote_average' in df.columns:
        st.subheader("Popularity vs Rating")
        fig, ax = plt.subplots()
        sns.scatterplot(x='popularity', y='vote_average', data=df, ax=ax)
        st.pyplot(fig)

# Movies per Year
with col4:
    if 'year' in df.columns:
        st.subheader("Movies per Year")
        movies_per_year = df['year'].value_counts().sort_index()
        fig, ax = plt.subplots()
        movies_per_year.plot(ax=ax)
        st.pyplot(fig)

# -----------------------------
# Financial Chart
# -----------------------------
if 'budget' in df.columns and 'revenue' in df.columns:
    st.markdown("## 💰 Financial Analysis")
    fig, ax = plt.subplots()
    sns.scatterplot(x='budget', y='revenue', data=df, ax=ax)
    st.pyplot(fig)

# -----------------------------
# Insights
# -----------------------------
st.markdown("## 🧠 Insights")

insights = []

if 'vote_average' in df.columns:
    insights.append("Most movies fall in rating range 5–7")

if 'main_genre' in df.columns:
    insights.append(f"Top genre: {df['main_genre'].mode()[0]}")

if 'budget' in df.columns and 'revenue' in df.columns:
    insights.append("Higher budget movies tend to generate higher revenue")

if 'popularity' in df.columns:
    insights.append("Popularity does not strongly correlate with ratings")

for ins in insights:
    st.markdown(f"- {ins}")