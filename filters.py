def apply_filters(
    df,
    year_range=None,
    genres=None,
    platforms=None,
    publisher_search="",
    sales_range=None
):
    """Apply dashboard filters and return the filtered dataset."""

    filtered_df = df.copy()

    # 1. Filter by year
    if year_range is not None:
        filtered_df = filtered_df[
            filtered_df["Year"].between(
                year_range[0], year_range[1]
            )
        ]

    # 2. Filter by genre
    if genres is not None:
        filtered_df = filtered_df[
            filtered_df["Genre"].isin(genres)
        ]

    # 3. Filter by platform
    if platforms is not None:
        filtered_df = filtered_df[
            filtered_df["Platform"].isin(platforms)
        ]

    # 4. Search publisher
    if publisher_search.strip():
        filtered_df = filtered_df[
            filtered_df["Publisher"].str.contains(
                publisher_search,
                case=False,
                na=False
            )
        ]

    # 5. Filter by global sales
    if sales_range is not None:
        filtered_df = filtered_df[
            filtered_df["Global_Sales"].between(
                sales_range[0], sales_range[1]
            )
        ]

    return filtered_df