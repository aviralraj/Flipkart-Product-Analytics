import streamlit as st
import mysql.connector
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Flipkart Analytics Dashboard",
    page_icon="🛒",
    layout="wide"
)

# Title
st.title("🛒 Flipkart Product Analytics Dashboard")
st.subheader("Ecommerce Business Intelligence & Analytics")

# Database
@st.cache_data
def load_data():
    conn = mysql.connector.connect(
        host=st.secrets["mysql"]["host"],
        user=st.secrets["mysql"]["user"],
        password=st.secrets["mysql"]["password"],
        database=st.secrets["mysql"]["database"],
        port=st.secrets["mysql"]["port"]
    )

    df = pd.read_sql(
        "SELECT * FROM flipkart_products",
        conn
    )

    conn.close()
    return df


df = load_data()

# Sidebar - Only one set of filters
st.sidebar.title("📊 Dashboard Filters")



min_price = int(df["discount_price"].min())

max_price = int(df["discount_price"].max())

selected_price = st.sidebar.slider(
    "Select Selling Price Range (₹)",
    min_value=min_price,
    max_value=max_price,
    value=(min_price, max_price),
    key="price_filter"
)

categories = ["All Categories"] + sorted(df["category"].dropna().unique().tolist())

selected_category = st.sidebar.selectbox(
    "Category",
    categories,
    key="category_filter"
)


brands = ["All Brands"] + sorted(df["brand"].dropna().unique().tolist())

selected_brand = st.sidebar.selectbox(
    "Brand",
    brands,
    key="brand_filter"
)


sub_categories = ["All Sub-Categories"] + sorted(
    df["sub_category"].dropna().unique().tolist()
)

selected_sub_category = st.sidebar.selectbox(
    "Sub-Category",
    sub_categories,
    key="sub_category_filter"
)


sellers = ["All Sellers"] + sorted(df["seller_name"].dropna().unique().tolist())

selected_seller = st.sidebar.selectbox(
    "Seller",
    sellers,
    key="seller_filter"
)


selected_rating = st.sidebar.slider(
    "Minimum Rating",
    min_value=0.0,
    max_value=5.0,
    value=0.0,
    step=0.5,
    key="rating_filter"
)


selected_discount = st.sidebar.slider(
    "Discount Range (%)",
    min_value=0.0,
    max_value=100.0,
    value=(0.0, 100.0),
    step=1.0,
    key="discount_filter"
)


stock_options = ["All Stock Status"] + sorted(df["stock_status"].dropna().unique().tolist())

selected_stock = st.sidebar.selectbox(
    "Stock Status",
    stock_options,
    key="stock_filter"
)



filtered_df = df.copy()


if selected_category != "All Categories":
    filtered_df = filtered_df[
        filtered_df["category"] == selected_category
    ]


if selected_brand != "All Brands":
    filtered_df = filtered_df[
        filtered_df["brand"] == selected_brand
    ]


if selected_sub_category != "All Sub-Categories":
    filtered_df = filtered_df[
        filtered_df["sub_category"] == selected_sub_category
    ]


if selected_seller != "All Sellers":
    filtered_df = filtered_df[
        filtered_df["seller_name"] == selected_seller
    ]

# Selling Price
filtered_df = filtered_df[
    filtered_df["discount_price"].between(
        selected_price[0], selected_price[1]
    )
]

filtered_df = filtered_df[
    filtered_df["rating"] >= selected_rating
]


filtered_df = filtered_df[
    filtered_df["discount_percentage"].between(
        selected_discount[0], selected_discount[1]
    )
]


if selected_stock != "All Stock Status":
    filtered_df = filtered_df[
        filtered_df["stock_status"] == selected_stock
    ]

st.sidebar.write(
    f"Filtered Products: {len(filtered_df):,}"
)


if filtered_df.empty:
    st.warning("⚠️ No products found for the selected filters.")
    st.info("Please change your filters to view products.")
    st.stop()


st.subheader("📈 Key Performance Indicators")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Products", f"{len(filtered_df):,}")
c2.metric("Total Brands", filtered_df["brand"].nunique())
c3.metric(
    "Average Discount",
    f"{filtered_df['discount_percentage'].mean():.2f}%"
)
c4.metric(
    "Average Rating",
    f"{filtered_df['rating'].mean():.2f} ⭐"
)

st.divider()


st.subheader("📊 Category-wise Product Analysis")

category_df = filtered_df.groupby("category").size().reset_index(
    name="total_products"
)

fig1 = px.bar(
    category_df,
    x="category",
    y="total_products",
    color="category",
    text="total_products",
    title="Products by Category"
)

st.plotly_chart(fig1, use_container_width=True)

# Brand Chart
st.subheader("🏷️ Top 10 Brands")

brand_df = (
    filtered_df.groupby("brand")
    .size()
    .reset_index(name="total_products")
    .sort_values("total_products", ascending=False)
    .head(10)
)

fig2 = px.bar(
    brand_df,
    x="total_products",
    y="brand",
    orientation="h",
    color="brand",
    text="total_products",
    title="Top Brands by Product Count"
)

fig2.update_layout(
    yaxis=dict(categoryorder="total ascending"),
    showlegend=False
)

st.plotly_chart(fig2, use_container_width=True)

# Discount Chart
st.subheader("💰 Discount Analysis")

discount_df = filtered_df.groupby("category")[
    "discount_percentage"
].mean().reset_index()

fig3 = px.bar(
    discount_df,
    x="category",
    y="discount_percentage",
    color="category",
    text="discount_percentage",
    title="Average Discount by Category"
)

st.plotly_chart(fig3, use_container_width=True)

# Stock Chart
st.subheader("📦 Stock Status")

stock_df = filtered_df.groupby("stock_status").size().reset_index(
    name="total_products"
)

fig4 = px.pie(
    stock_df,
    names="stock_status",
    values="total_products",
    hole=0.4,
    title="Stock Distribution"
)

fig4.update_traces(textinfo="label+percent+value")

st.plotly_chart(fig4, use_container_width=True)

# Rating Chart
st.subheader("⭐ Rating Analysis")

rating_df = filtered_df.groupby("rating_category").size().reset_index(
    name="total_products"
)

fig5 = px.pie(
    rating_df,
    names="rating_category",
    values="total_products",
    hole=0.4,
    title="Rating Distribution"
)

fig5.update_traces(textinfo="label+percent+value")

st.plotly_chart(fig5, use_container_width=True)



st.subheader("🏪 Seller Performance Analysis")

seller_df = (
    filtered_df.groupby("seller_name")
    .agg(
        total_products=("product_id", "count"),
        average_rating=("rating", "mean"),
        average_discount=("discount_percentage", "mean")
    )
    .reset_index()
    .sort_values("total_products", ascending=False)
    .head(10)
)

fig6 = px.bar(
    seller_df,
    x="seller_name",
    y="total_products",
    color="seller_name",
    text="total_products",
    title="Top 10 Sellers by Product Count"
)

st.plotly_chart(fig6, use_container_width=True)

st.dataframe(
    seller_df.round(2),
    use_container_width=True,
    hide_index=True
)



st.subheader("💰 Retail Price vs Discount Price Analysis")

price_df = (
    filtered_df.groupby("category")
    .agg(
        average_retail_price=("retail_price", "mean"),
        average_discount_price=("discount_price", "mean")
    )
    .reset_index()
)

price_df = price_df.melt(
    id_vars="category",
    value_vars=["average_retail_price", "average_discount_price"],
    var_name="price_type",
    value_name="average_price"
)

fig7 = px.bar(
    price_df,
    x="category",
    y="average_price",
    color="price_type",
    barmode="group",
    text_auto=".2s",
    title="Category-wise Retail Price vs Discount Price"
)

st.plotly_chart(fig7, use_container_width=True)




st.subheader("⭐ Rating vs Review Count Analysis")

rating_review_df = filtered_df.dropna(
    subset=["rating", "num_reviews"]
)

fig8 = px.scatter(
    rating_review_df,
    x="rating",
    y="num_reviews",
    color="category",
    hover_data=["product_name", "brand", "seller_name"],
    title="Relationship Between Product Rating and Reviews",
    labels={
        "rating": "Product Rating",
        "num_reviews": "Number of Reviews"
    }
)

st.plotly_chart(fig8, use_container_width=True)




st.subheader("💡 Business Insights")

col1, col2 = st.columns(2)

# Top Category
top_category = filtered_df["category"].value_counts().idxmax()

col1.info(f"🏆 Most Products Category: {top_category}")

# Top Seller
top_seller = filtered_df["seller_name"].value_counts().idxmax()

col2.info(f"🏪 Top Seller: {top_seller}")

col3, col4 = st.columns(2)

# Average Discount
avg_discount = filtered_df["discount_percentage"].mean()

col3.success(f"💰 Average Discount: {avg_discount:.2f}%")

# Highest Rated Category
top_rated_category = (
    filtered_df.groupby("category")["rating"]
    .mean()
    .idxmax()
)

col4.success(f"⭐ Highest Rated Category: {top_rated_category}")



st.subheader("📋 Product Details")

st.dataframe(
    filtered_df[
        [
            "product_name",
            "category",
            "brand",
            "retail_price",
            "discount_price",
            "discount_percentage",
            "rating",
            "stock_status"
        ]
    ],
    use_container_width=True,
    hide_index=True
)

# Download CSV

st.subheader("📥 Download Your Data")

csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Filtered Products CSV",
    data=csv_data,
    file_name="flipkart_filtered_products.csv",
    mime="text/csv"
)

