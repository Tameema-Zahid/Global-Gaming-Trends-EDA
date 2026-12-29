🎮 Exploring Global Gaming Trends Through Data Visualization

1. Project Overview

This project performs Exploratory Data Analysis (EDA) on global video game sales data.

The main objective is to explore gaming trends, understand regional sales performance, identify popular genres and platforms, and present meaningful insights through interactive visualizations.

A Streamlit dashboard is developed to make the analysis easy to explore.

2. Project Objectives

- Analyze global video game sales.
- Identify the most popular gaming genres.
- Compare sales across different regions.
- Explore platform and publisher performance.
- Study yearly gaming sales trends.
- Present findings through interactive charts and filters.

3. Dataset Information

Dataset: Video Game Sales

Source: Kaggle

Dataset Link: https://www.kaggle.com/datasets/gregorut/videogamesales

- Original records: 16,598
- Cleaned records: 16,291
- Total columns: 11

The dataset contains information about game names, platforms, release years, genres, publishers and regional sales.

Sales values are measured in millions.

4. Technologies and Libraries

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Streamlit

5. Data Cleaning

The following preprocessing steps were performed:

- Identified missing values.
- Removed records with missing Year or Publisher.
- Converted Year into integer format.
- Checked duplicate records.
- Saved the cleaned dataset separately.

6. Visualizations

The dashboard contains ten chart types:

1. Line Chart
2. Bar Chart
3. Pie Chart
4. Histogram
5. Scatter Plot
6. Box Plot
7. Heatmap
8. Area Chart
9. Count Plot
10. Violin Plot

7. Dashboard Features

- Interactive year-range filter.
- Genre selection.
- Platform selection.
- Publisher search.
- Global sales range filter.
- Reset All Filters button.
- Four KPI cards.
- Filtered dataset preview.
- Interactive charts that respond to filters.
- Dark-themed dashboard interface.

8. Key Findings

- Action is the leading genre by total global sales in the cleaned dataset.
- PS2 is the leading platform by total global sales.
- Nintendo has the highest total sales among publishers.
- North America has the highest regional sales.
- 2008 recorded the highest yearly global sales.

9. Project Structure

Video_Game_Sales_Analysis/
│
├── DATA/
│   ├── vgsales.csv
│   └── vgsales_cleaned.csv
│
├── notebooks/
│   └── analysis.ipynb
│
├── app.py
├── app_backup.py
├── charts.py
├── filters.py
├── requirements.txt
└── README.md

10. Installation and Execution

Install the required libraries:

pip install -r requirements.txt

Run the dashboard:

python -m streamlit run app.py

The dashboard will open in your web browser.

11. Conclusion

This project demonstrates how Exploratory Data Analysis and data visualization can transform raw data into meaningful information.

The interactive dashboard provides an accessible way to explore global gaming trends and compare video game sales across different categories and regions.

---

Project Title: Exploring Global Gaming Trends Through Data Visualization

Project Type: Individual EDA Project

Year: 2026