import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ==========================================
# 1. DASHBOARD COLORS
# ==========================================

BG = "#11182E"
PURPLE = "#A78BFA"
CYAN = "#67E8F9"

COLORS = [
    "#A78BFA", "#67E8F9", "#F472B6",
    "#FBBF24", "#34D399", "#FB7185",
    "#818CF8", "#2DD4BF", "#C084FC",
    "#F97316", "#60A5FA", "#E879F9"
]


# ==========================================
# 2. CHART HELPER FUNCTION
# ==========================================

def prepare_chart():
    fig, ax = plt.subplots(figsize=(9, 4.5))

    fig.patch.set_facecolor(BG)
    ax.set_facecolor("#202A4A")

    ax.tick_params(colors="white")
    ax.xaxis.label.set_color("white")
    ax.yaxis.label.set_color("white")
    ax.title.set_color("white")

    for spine in ax.spines.values():
        spine.set_color("#475569")

    return fig, ax


# ==========================================
# 3. RENDER ALL TEN CHARTS
# ==========================================

def render_charts(filtered_df):

    sns.set_theme(style="darkgrid")

    if filtered_df.empty:
        st.warning("No data found. Please adjust your filters.")
        return

    st.header("📊 Gaming Data Visualizations")

    regions = [
        "NA_Sales", "EU_Sales",
        "JP_Sales", "Other_Sales"
    ]

    # Yearly sales
    yearly_sales = (
        filtered_df.groupby("Year")["Global_Sales"]
        .sum()
        .reset_index()
    )

    # Regional sales
    region_sales = filtered_df[regions].sum().reset_index()
    region_sales.columns = ["Region", "Sales"]

    region_sales["Region"] = region_sales["Region"].replace({
        "NA_Sales": "North America",
        "EU_Sales": "Europe",
        "JP_Sales": "Japan",
        "Other_Sales": "Other"
    })

    # ======================================
    # CHART 1: LINE CHART
    # ======================================

    st.subheader("📈 1. Yearly Global Sales Trend")

    fig, ax = prepare_chart()

    sns.lineplot(
        data=yearly_sales,
        x="Year",
        y="Global_Sales",
        marker="o",
        color=CYAN,
        linewidth=2.5,
        ax=ax
    )

    ax.set_title("Global Video Game Sales Over Years")
    ax.set_xlabel("Year")
    ax.set_ylabel("Global Sales (Millions)")

    st.pyplot(fig)
    plt.close(fig)

    # ======================================
    # CHART 2: BAR CHART
    # ======================================

    st.subheader("📊 2. Regional Sales Comparison")

    fig, ax = prepare_chart()

    sns.barplot(
        data=region_sales,
        x="Region",
        y="Sales",
        hue="Region",
        palette=COLORS[:4],
        legend=False,
        ax=ax
    )

    ax.set_title("Video Game Sales by Region")
    ax.set_xlabel("Region")
    ax.set_ylabel("Sales (Millions)")
    ax.tick_params(axis="x", rotation=15)

    st.pyplot(fig)
    plt.close(fig)

    # ======================================
    # CHART 3: PIE CHART
    # ======================================

    st.subheader("🌍 3. Regional Sales Distribution")

    fig, ax = plt.subplots(figsize=(8, 5))
    fig.patch.set_facecolor(BG)
    ax.set_facecolor(BG)

    if region_sales["Sales"].sum() > 0:
        ax.pie(
            region_sales["Sales"],
            labels=region_sales["Region"],
            autopct="%1.1f%%",
            colors=COLORS[:4],
            startangle=90,
            textprops={"color": "white"},
            wedgeprops={"edgecolor": BG, "linewidth": 2}
        )

    ax.set_title(
        "Percentage of Sales by Region",
        color="white"
    )

    st.pyplot(fig)
    plt.close(fig)

    # ======================================
    # CHART 4: HISTOGRAM
    # ======================================

    st.subheader("📉 4. Global Sales Distribution")

    fig, ax = prepare_chart()

    sns.histplot(
        data=filtered_df,
        x="Global_Sales",
        bins=30,
        color=PURPLE,
        kde=True,
        ax=ax
    )

    ax.set_title("Distribution of Global Sales")
    ax.set_xlabel("Global Sales (Millions)")
    ax.set_ylabel("Number of Games")

    st.pyplot(fig)
    plt.close(fig)

    # ======================================
    # CHART 5: SCATTER PLOT
    # ======================================

    st.subheader("🔵 5. North America vs Europe Sales")

    fig, ax = prepare_chart()

    sns.scatterplot(
        data=filtered_df,
        x="NA_Sales",
        y="EU_Sales",
        hue="Genre",
        palette="husl",
        alpha=0.7,
        s=45,
        ax=ax
    )

    ax.set_title("North American vs European Sales")
    ax.set_xlabel("North America Sales (Millions)")
    ax.set_ylabel("Europe Sales (Millions)")

    ax.legend(
        title="Genre",
        bbox_to_anchor=(1.02, 1),
        loc="upper left"
    )

    st.pyplot(fig)
    plt.close(fig)

    # ======================================
    # CHART 6: BOX PLOT
    # ======================================

    st.subheader("📦 6. Regional Sales Box Plot")

    fig, ax = prepare_chart()

    sns.boxplot(
        data=filtered_df[regions],
        palette=COLORS[:4],
        ax=ax
    )

    ax.set_title("Sales Distribution Across Regions")
    ax.set_xlabel("Region")
    ax.set_ylabel("Sales (Millions)")

    st.pyplot(fig)
    plt.close(fig)

    # ======================================
    # CHART 7: HEATMAP
    # ======================================

    st.subheader("🔥 7. Correlation Heatmap")

    numeric_df = filtered_df.select_dtypes(
        include="number"
    )

    correlation = numeric_df.corr()

    fig, ax = plt.subplots(figsize=(10, 6))
    fig.patch.set_facecolor(BG)

    sns.heatmap(
        correlation,
        annot=True,
        cmap="coolwarm",
        fmt=".2f",
        linewidths=0.5,
        ax=ax
    )

    ax.set_title(
        "Correlation Between Numerical Variables",
        color="white"
    )

    ax.tick_params(colors="white")

    st.pyplot(fig)
    plt.close(fig)

    # ======================================
    # CHART 8: AREA CHART
    # ======================================

    st.subheader("🌊 8. Yearly Sales Area Chart")

    fig, ax = prepare_chart()

    ax.fill_between(
        yearly_sales["Year"],
        yearly_sales["Global_Sales"],
        color=PURPLE,
        alpha=0.5
    )

    ax.plot(
        yearly_sales["Year"],
        yearly_sales["Global_Sales"],
        color=CYAN,
        linewidth=2
    )

    ax.set_title("Yearly Global Sales Growth")
    ax.set_xlabel("Year")
    ax.set_ylabel("Global Sales (Millions)")

    st.pyplot(fig)
    plt.close(fig)

    # ======================================
    # CHART 9: COUNT PLOT
    # ======================================

    st.subheader("🎯 9. Number of Games by Genre")

    fig, ax = prepare_chart()

    sns.countplot(
        data=filtered_df,
        y="Genre",
        hue="Genre",
        order=filtered_df["Genre"].value_counts().index,
        palette="husl",
        legend=False,
        ax=ax
    )

    ax.set_title("Number of Games in Each Genre")
    ax.set_xlabel("Number of Games")
    ax.set_ylabel("Genre")

    st.pyplot(fig)
    plt.close(fig)

    # ======================================
    # CHART 10: VIOLIN PLOT
    # ======================================

    st.subheader("🎻 10. Global Sales by Genre")

    top_genres = (
        filtered_df["Genre"]
        .value_counts()
        .head(8)
        .index
    )

    violin_df = filtered_df[
        filtered_df["Genre"].isin(top_genres)
    ]

    fig, ax = prepare_chart()

    sns.violinplot(
        data=violin_df,
        x="Genre",
        y="Global_Sales",
        hue="Genre",
        palette="husl",
        legend=False,
        inner="quartile",
        cut=0,
        ax=ax
    )

    ax.set_title("Global Sales Distribution by Genre")
    ax.set_xlabel("Genre")
    ax.set_ylabel("Global Sales (Millions)")
    ax.tick_params(axis="x", rotation=30)

    st.pyplot(fig)
    plt.close(fig)