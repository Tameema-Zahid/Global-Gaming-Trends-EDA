import streamlit as st
import pandas as pd

from filters import apply_filters
from charts import render_charts

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Global Gaming Analytics",
    page_icon="🎮",
    layout="wide"
)

# ==========================================
# 2. LOAD DATASET
# ==========================================

df = pd.read_csv("DATA/vgsales_cleaned.csv")

# ==========================================
# 3. COLOR THEME
# ==========================================

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0B1020, #151B35);
    color: #F1F5F9;
}
h1 {
    color: #A78BFA !important;
    font-size: 38px !important;
    font-weight: 800 !important;
}
h2, h3 {
    color: #67E8F9 !important;
}
p, label {
    color: #CBD5E1;
}
div[data-testid="stMetric"] {
    background: linear-gradient(135deg, #202A4A, #303B65);
    border: 1px solid #6366F1;
    padding: 20px;
    border-radius: 15px;
    box-shadow: 0 4px 15px rgba(99,102,241,0.2);
}
div[data-testid="stMetricLabel"] {
    color: #C4B5FD;
}
div[data-testid="stMetricValue"] {
    color: #FFFFFF;
    font-size: 28px;
}
section[data-testid="stSidebar"] {
    background: #11182E;
}
</style>
""", unsafe_allow_html=True)

# ==========================================
# 4. DASHBOARD TITLE
# ==========================================

st.title("🎮 Exploring Global Gaming Trends")
st.subheader("GLOBAL VIDEO GAME SALES ANALYTICS")

st.write(
    "Explore video game sales across genres, platforms, "
    "publishers, regions and years through interactive charts."
)

st.divider()

# ==========================================
# 5. SIDEBAR FILTERS
# ==========================================

st.sidebar.title("🎛️ Dashboard Filters")
st.sidebar.write("Customize your data exploration.")

min_year = int(df["Year"].min())
max_year = int(df["Year"].max())

all_genres = sorted(df["Genre"].unique().tolist())
all_platforms = sorted(df["Platform"].unique().tolist())

min_sales = float(df["Global_Sales"].min())
max_sales = float(df["Global_Sales"].max())

# Initialize filter values
if "year_range" not in st.session_state:
    st.session_state.year_range = (min_year, max_year)

if "genres" not in st.session_state:
    st.session_state.genres = all_genres.copy()

if "platforms" not in st.session_state:
    st.session_state.platforms = all_platforms.copy()

if "publisher_search" not in st.session_state:
    st.session_state.publisher_search = ""

if "sales_range" not in st.session_state:
    st.session_state.sales_range = (min_sales, max_sales)

# Reset function
def reset_filters():
    st.session_state.year_range = (min_year, max_year)
    st.session_state.genres = all_genres.copy()
    st.session_state.platforms = all_platforms.copy()
    st.session_state.publisher_search = ""
    st.session_state.sales_range = (min_sales, max_sales)

# Reset button
st.sidebar.button(
    "🔄 Reset All Filters",
    on_click=reset_filters,
    use_container_width=True
)

# Year filter
year_range = st.sidebar.slider(
    "Select Year Range",
    min_value=min_year,
    max_value=max_year,
    key="year_range"
)

# Genre filter
genres = st.sidebar.multiselect(
    "Select Genre",
    options=all_genres,
    key="genres"
)

# Platform filter
platforms = st.sidebar.multiselect(
    "Select Platform",
    options=all_platforms,
    key="platforms"
)

# Publisher search
publisher_search = st.sidebar.text_input(
    "Search Publisher",
    key="publisher_search"
)

# Sales filter
sales_range = st.sidebar.slider(
    "Global Sales Range (Millions)",
    min_value=min_sales,
    max_value=max_sales,
    key="sales_range"
)

# ==========================================
# 6. APPLY FILTERS FROM filters.py
# ==========================================

filtered_df = apply_filters(
    df,
    year_range,
    genres,
    platforms,
    publisher_search,
    sales_range
)

# ==========================================
# 7. KPI CARDS
# ==========================================

st.subheader("📊 Key Performance Indicators")

total_games = len(filtered_df)
total_sales = filtered_df["Global_Sales"].sum()

average_sales = (
    filtered_df["Global_Sales"].mean()
    if not filtered_df.empty else 0
)

total_genres = filtered_df["Genre"].nunique()

col1, col2, col3, col4 = st.columns(4)

col1.metric("🎮 Total Games", f"{total_games:,}")
col2.metric("🌍 Global Sales", f"{total_sales:,.2f} M")
col3.metric("📈 Average Sales", f"{average_sales:.2f} M")
col4.metric("🎯 Total Genres", total_genres)

st.divider()

# ==========================================
# 8. FILTERED DATASET PREVIEW
# ==========================================

st.subheader("📁 Filtered Dataset Preview")

st.caption(
    f"Showing {len(filtered_df):,} games after filtering."
)

if not filtered_df.empty:
    st.dataframe(
        filtered_df.head(10),
        use_container_width=True
    )
else:
    st.warning("No data found. Please adjust your filters.")

# ==========================================
# 9. DISPLAY CHARTS FROM charts.py
# ==========================================

render_charts(filtered_df)

# ==========================================
# 10. PROJECT INFORMATION
# ==========================================

st.divider()

st.subheader("ℹ️ About This Project")

st.write("""
This project performs Exploratory Data Analysis (EDA)
on global video game sales data.

It investigates:
- Popular video game genres
- Gaming platform performance
- Publisher performance
- Regional sales distribution
- Global gaming trends over time

**Technologies:** Python, Pandas, NumPy, Matplotlib,
Seaborn and Streamlit.
""")

st.caption("Global Gaming Trends | EDA Project | 2026")