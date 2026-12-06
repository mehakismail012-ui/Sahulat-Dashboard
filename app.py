
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Bookings & Payments Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Bookings & Payments Dashboard")
st.caption("Bookings and Payments Analysis")

try:
    bookings = pd.read_csv("bookings_clean.csv")
    payments = pd.read_csv("payments_clean.csv")

except FileNotFoundError as e:
    st.error(f"File not found: {e}")
    st.stop()

except pd.errors.EmptyDataError:
    st.error("One of the CSV files is empty.")
    st.stop()

except pd.errors.ParserError as e:
    st.error(f"CSV parsing error: {e}")
    st.stop()

except Exception as e:
    st.error(f"Unexpected error: {e}")
    st.stop()


area_col = next(
    (c for c in bookings.columns if c.lower() == "area"),
    None
)

payment_col = next(
    (c for c in payments.columns
     if c.lower().replace("_", " ") in
     ["payment method", "payment type", "method"]),
    None
)

if area_col is None:
    st.error("Area column is missing from bookings_clean.csv")
    st.stop()

if payment_col is None:
    st.error("Payment method column is missing from payments_clean.csv")
    st.stop()

st.sidebar.header("Dashboard Filters")

area_list = sorted(
    bookings[area_col].dropna().astype(str).unique()
)

selected_area = st.sidebar.selectbox(
    "Select Area",
    ["All Areas"] + area_list
)

# Filter bookings
if selected_area == "All Areas":
    filtered_bookings = bookings.copy()
else:
    filtered_bookings = bookings[
        bookings[area_col].astype(str) == selected_area
    ].copy()

before = 8133
after = len(bookings)
total_payments = len(payments)

col1, col2, col3 = st.columns(3)

col1.metric(
    label="Before Cleaning",
    value=f"{before:,}"
)

col2.metric(
    label="After Cleaning",
    value=f"{after:,}",
    delta=f"{after - before:,}"
)

col3.metric(
    label="Total Payments",
    value=f"{total_payments:,}"
)

st.divider()


chart1, chart2, chart3 = st.columns(3)

with chart1:
    st.subheader("Top 5 Areas")

    top_areas = (
        filtered_bookings[area_col]
        .value_counts()
        .head(5)
        .reset_index()
    )

    top_areas.columns = ["Area", "Bookings"]

    fig1 = px.bar(
        top_areas,
        x="Area",
        y="Bookings",
        color="Bookings",
        title="Top 5 Areas by Bookings",
        color_continuous_scale="Blues"
    )

    fig1.update_layout(
        xaxis_title="Area",
        yaxis_title="Bookings",
        showlegend=False
    )

    st.plotly_chart(fig1, use_container_width=True)

with chart2:
    st.subheader("Payment Methods")

    payment_data = payments.copy()

    fig2 = px.bar(
        payment_data[payment_col]
        .fillna("Unknown")
        .value_counts()
        .reset_index()
        .rename(columns={
            payment_col: "Payment Method",
            "count": "Count"
        }),
        x="Payment Method",
        y="Count",
        color="Payment Method",
        title="Payments by Method",
        color_discrete_sequence=px.colors.qualitative.Set2
    )

    fig2.update_layout(
        xaxis_title="Payment Method",
        yaxis_title="Number of Payments",
        showlegend=False
    )

    st.plotly_chart(fig2, use_container_width=True)

with chart3:
    st.subheader("Before vs After Cleaning")

    cleaning_data = pd.DataFrame({
        "Stage": ["Before Cleaning", "After Cleaning"],
        "Records": [8133, len(bookings)]
    })

    fig3 = px.bar(
        cleaning_data,
        x="Stage",
        y="Records",
        color="Stage",
        title="Bookings Cleaning Comparison",
        color_discrete_sequence=["#F39C12", "#2ECC71"],
        text="Records"
    )

    fig3.update_traces(textposition="outside")

    fig3.update_layout(
        xaxis_title="Cleaning Stage",
        yaxis_title="Number of Records",
        showlegend=False
    )

    st.plotly_chart(fig3, use_container_width=True)


st.divider()

st.subheader("📋 Top 10 Bookings Records")

st.dataframe(
    filtered_bookings.head(10),
    use_container_width=True,
    hide_index=True
)

with st.expander("View Dataset Information"):

    col1, col2 = st.columns(2)

    with col1:
        st.write("**Bookings Dataset**")
        st.write(f"Total Rows: {bookings.shape[0]}")
        st.write(f"Total Columns: {bookings.shape[1]}")

    with col2:
        st.write("**Payments Dataset**")
        st.write(f"Total Rows: {payments.shape[0]}")
        st.write(f"Total Columns: {payments.shape[1]}")


st.success("Dashboard loaded successfully!")

