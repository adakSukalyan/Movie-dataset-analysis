# 🎬 Movie Dataset Analysis & Interactive Dashboard (TMDB 5000)

---

## 📌 Project Overview

This project presents an end-to-end data analysis of the TMDB 5000 Movies dataset to uncover insights about movie ratings, genres, popularity, and financial performance.

An interactive dashboard built with Streamlit enables intuitive exploration of trends and patterns derived from the dataset.

---

## 📸 Dashboard Preview

<p align="center">
  <img src="screenshots/dashboard.png" width="800"/>
</p>

---

## 🎯 Objectives

* Perform data cleaning and preprocessing
* Analyze movie ratings, genres, and popularity
* Visualize patterns using statistical techniques
* Build an interactive dashboard for data exploration

---

## 📊 Dataset Information

* **Source:** TMDB 5000 Movies Dataset (Kaggle)
* **Features include:**

  * Movie titles
  * Genres
  * Ratings (`vote_average`)
  * Popularity
  * Budget & revenue
  * Release dates

---

## 🛠️ Tech Stack

* **Python**
* **Pandas** – data manipulation
* **Matplotlib & Seaborn** – visualization
* **Streamlit** – dashboard development

---

## 💡 Skills Demonstrated

* Data Cleaning & Preprocessing
* Exploratory Data Analysis (EDA)
* Data Visualization
* Dashboard Development
* Real-world Dataset Handling

---

## 📁 Project Structure

```id="yxvsl5"
movie-dataset-analysis/
│── data/
│   └── tmdb_5000_movies.csv
│
│── notebooks/
│   └── movie_analysis.ipynb
│
│── screenshots/
│   └── dashboard.png
│
│── app.py
│── requirements.txt
│── README.md
│── .gitignore
```

---

## 🔍 Exploratory Data Analysis (EDA)

Key steps performed:

* Handling missing values
* Converting date columns
* Extracting genres from JSON format
* Feature engineering (year, main genre)

---

## 📈 Key Insights

* Most movies have ratings between **5–7**
* **Drama and Action** are the most dominant genres
* Higher budget movies tend to generate higher revenue
* Popularity does not strongly correlate with ratings
* Movie production increased significantly after 2000

---

## 📊 Dashboard Features

* Interactive visualizations of ratings and trends
* Genre distribution analysis
* Popularity vs rating analysis
* Year-wise movie release trends
* Budget vs revenue comparison

---

## 🚀 How to Run the Project

### 1. Clone the repository

```
git clone https://github.com/your-username/movie-dataset-analysis.git
cd movie-dataset-analysis
```

### 2. Install dependencies

```
pip install -r requirements.txt
```

### 3. Run the dashboard

```
python -m streamlit run app.py
```

---

## 💡 Future Improvements

* Add machine learning model for movie success prediction
* Deploy dashboard on cloud (Streamlit Cloud)
* Add interactive charts using Plotly
* Enhance UI/UX

---

## 📌 Use Case

This project demonstrates the ability to:

* Perform end-to-end data analysis
* Build interactive dashboards
* Extract meaningful insights from real-world datasets

---

## 🚀 Project Outcome

This project showcases a complete data science workflow—from raw data preprocessing to visualization and dashboard development—making it suitable for real-world analytics applications.

---

## 👨‍💻 Author

**Sukalyan Adak**

* B.Tech CSE (AI/ML) Student
* Interested in Data Science, Machine Learning & Full Stack Development

---

## ⭐ If you found this project useful

Give it a ⭐ on GitHub!
