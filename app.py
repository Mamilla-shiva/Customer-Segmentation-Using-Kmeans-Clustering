
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Customer Segmentation Analytics",
    page_icon="📊",
    layout="wide"
)

# --------------------------------------------------
# 2. CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>
    .main {
        background-color: #F7F9FC;
    }

    .block-container {
        padding-top: 1.5rem;
    }

    div[data-testid="stMetric"] {
        background-color: Blue;
        border: 1px solid #E5E7EB;
        padding: 18px;
        border-radius: 10px;
    }

    h1, h2, h3 {
        color: #1E293B;
    }
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# 3. LOAD DATA
# --------------------------------------------------

@st.cache_data
def load_data():
    data = pd.read_csv("rfm_f.csv")
    data = data.iloc[:, 0].str.split(",", expand=True)
    data.columns = ["CustomerID",
            "Recency",
            "Frequency",
            "Monetary",
            "Cluster",
            "Customer_segment"]

    # Handle accidental combined-column CSV headers
    if len(data.columns) == 1 and "," in data.columns[0]:
        data = pd.read_csv("customer_segments.csv", sep=",")

    data.columns = data.columns.str.strip()

    # Handle numeric data types
    for col in ["Recency", "Frequency", "Monetary", "Cluster"]:
        data[col] = pd.to_numeric(data[col], errors="coerce")

    data = data.dropna(
        subset=["CustomerID", "Recency", "Frequency",
                "Monetary", "Cluster", "Customer_segment"]
    )

    return data


df = load_data()


# --------------------------------------------------
# 4. SIDEBAR FILTERS
# --------------------------------------------------

st.sidebar.title("Customer Analytics")

st.sidebar.markdown("### Dashboard Filters")

segments = sorted(df["Customer_segment"].unique())

selected_segments = st.sidebar.multiselect(
    "Select Customer Segment",
    segments,
    default=segments
)

clusters = sorted(df["Cluster"].unique())

selected_clusters = st.sidebar.multiselect(
    "Select Cluster",
    clusters,
    default=clusters
)

filtered_df = df[
    (df["Customer_segment"].isin(selected_segments)) &
    (df["Cluster"].isin(selected_clusters))
]


# --------------------------------------------------
# 5. DASHBOARD HEADER
# --------------------------------------------------

st.title("📊 Customer Segmentation Dashboard")

st.markdown("""
Explore customer purchasing behaviour through
Recency, Frequency and Monetary (RFM) analysis.
""")

st.divider()


# --------------------------------------------------
# 6. KPI METRICS
# --------------------------------------------------

total_customers = filtered_df["CustomerID"].nunique()

total_revenue = filtered_df["Monetary"].sum()

avg_recency = filtered_df["Recency"].mean()

avg_frequency = filtered_df["Frequency"].mean()

avg_monetary = filtered_df["Monetary"].mean()

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Total Customers",
    f"{total_customers:,}"
)

c2.metric(
    "Total Customer Monetary Value",
    f"£{total_revenue:,.2f}"
)

c3.metric(
    "Average Recency",
    f"{avg_recency:.1f} Days" if pd.notna(avg_recency) else "N/A"
)

c4.metric(
    "Average Frequency",
    f"{avg_frequency:.1f}" if pd.notna(avg_frequency) else "N/A"
)

st.divider()


# --------------------------------------------------
# 7. CUSTOMER SEGMENTATION
# --------------------------------------------------

st.header("1. Customer Segmentation")

col1, col2 = st.columns(2)

segment_counts = (
    filtered_df["Customer_segment"]
    .value_counts()
    .reset_index()
)

segment_counts.columns = ["Segment", "Customers"]

with col1:

    fig = px.pie(
        segment_counts,
        names="Segment",
        values="Customers",
        hole=0.45,
        title="Customer Distribution by Segment"
    )

    fig.update_traces(textinfo="percent+label")

    st.plotly_chart(fig, use_container_width=True)


with col2:

    fig = px.bar(
        segment_counts,
        x="Segment",
        y="Customers",
        color="Segment",
        text="Customers",
        title="Number of Customers in Each Segment"
    )

    fig.update_layout(showlegend=False)

    st.plotly_chart(fig, use_container_width=True)


# --------------------------------------------------
# 8. RFM DISTRIBUTION
# --------------------------------------------------

st.divider()

st.header("2. RFM Analysis")

tab1, tab2, tab3 = st.tabs([
    "Recency",
    "Frequency",
    "Monetary"
])

with tab1:

    fig = px.histogram(
        filtered_df,
        x="Recency",
        color="Customer_segment",
        marginal="box",
        title="Distribution of Customer Recency",
        barmode="overlay"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.info(
        "Lower Recency indicates customers who purchased more recently."
    )


with tab2:

    fig = px.histogram(
        filtered_df,
        x="Frequency",
        color="Customer_segment",
        marginal="box",
        title="Distribution of Purchase Frequency",
        barmode="overlay"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.info(
        "Higher Frequency indicates customers who purchase more often."
    )


with tab3:

    fig = px.histogram(
        filtered_df,
        x="Monetary",
        color="Customer_segment",
        marginal="box",
        title="Distribution of Customer Spending",
        barmode="overlay"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.info(
        "Higher Monetary value indicates customers who spend more."
    )


# --------------------------------------------------
# 9. CLUSTER COMPARISON
# --------------------------------------------------

st.divider()

st.header("3. Cluster Performance Analysis")

cluster_summary = (
    filtered_df.groupby("Customer_segment")
    .agg(
        Customers=("CustomerID", "nunique"),
        Avg_Recency=("Recency", "mean"),
        Avg_Frequency=("Frequency", "mean"),
        Avg_Monetary=("Monetary", "mean"),
        Total_Revenue=("Monetary", "sum")
    )
    .round(2)
    .reset_index()
)

col1, col2 = st.columns(2)

with col1:

    fig = px.bar(
        cluster_summary,
        x="Customer_segment",
        y="Avg_Monetary",
        color="Customer_segment",
        title="Average Monetary Value by Segment",
        text_auto=".2f"
    )

    st.plotly_chart(fig, use_container_width=True)


with col2:

    fig = px.bar(
        cluster_summary,
        x="Customer_segment",
        y="Avg_Frequency",
        color="Customer_segment",
        title="Average Purchase Frequency by Segment",
        text_auto=".2f"
    )

    st.plotly_chart(fig, use_container_width=True)


# --------------------------------------------------
# 10. RFM SCATTER PLOTS
# --------------------------------------------------

st.divider()

st.header("4. Customer Behaviour Visualization")

col1, col2 = st.columns(2)

with col1:

    fig = px.scatter(
        filtered_df,
        x="Frequency",
        y="Monetary",
        color="Customer_segment",
        hover_data=["CustomerID", "Recency"],
        title="Frequency vs Monetary"
    )

    st.plotly_chart(fig, use_container_width=True)


with col2:

    fig = px.scatter(
        filtered_df,
        x="Recency",
        y="Monetary",
        color="Customer_segment",
        hover_data=["CustomerID", "Frequency"],
        title="Recency vs Monetary"
    )

    st.plotly_chart(fig, use_container_width=True)


# --------------------------------------------------
# 11. CUSTOMER EXPLORER
# --------------------------------------------------

st.divider()

st.header("5. Customer Explorer")

st.markdown(
    "Explore individual customer purchasing behaviour."
)

search_id = st.text_input(
    "Search Customer ID",
    placeholder="Enter Customer ID"
)

customer_view = filtered_df.copy()

if search_id:
    customer_view = customer_view[
        customer_view["CustomerID"].astype(str).str.contains(
            search_id, case=False, na=False
        )
    ]

st.dataframe(
    customer_view[
        [
            "CustomerID",
            "Recency",
            "Frequency",
            "Monetary",
            "Cluster",
            "Customer_segment"
        ]
    ],
    use_container_width=True,
    hide_index=True
)


# --------------------------------------------------
# 12. BUSINESS INSIGHTS
# --------------------------------------------------

st.divider()

st.header("6. Business Insights & Recommendations")

if not cluster_summary.empty:

    for _, row in cluster_summary.iterrows():

        segment = row["Customer_segment"]

        st.subheader(f"👥 {segment}")

        st.write(
            f"""
            - Number of customers: {row['Customers']:.0f}
            - Average Recency: {row['Avg_Recency']:.2f} days
            - Average Frequency: {row['Avg_Frequency']:.2f}
            - Average Monetary Value: £{row['Avg_Monetary']:,.2f}
            - Total Monetary Value: £{row['Total_Revenue']:,.2f}
            """
        )

        name = str(segment).lower()

        if "champion" in name or "loyal" in name or "high" in name:
            st.success(
                "Recommendation: Offer loyalty rewards, "
                "VIP benefits and exclusive product offers."
            )

        elif "risk" in name or "lost" in name or "inactive" in name:
            st.warning(
                "Recommendation: Launch personalized win-back "
                "campaigns and re-engagement offers."
            )

        elif "regular" in name or "potential" in name:
            st.info(
                "Recommendation: Encourage repeat purchases "
                "through loyalty programs and cross-selling."
            )

        else:
            st.info(
                "Recommendation: Study purchasing patterns "
                "and design targeted promotional campaigns."
            )


# --------------------------------------------------
# 13. DOWNLOAD REPORT
# --------------------------------------------------

st.divider()

st.header("7. Download Customer Segmentation Report")

csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Filtered Customer Data",
    data=csv,
    file_name="customer_segmentation_report.csv",
    mime="text/csv"
)

st.caption(
    "Customer Segmentation Analytics | "
    "RFM Analysis and K-Means Clustering"
)
