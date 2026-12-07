import streamlit as st
import pandas as pd
import plotly.express as px

@st.cache_data
def get_data_from_exel():
    df = pd.read_excel(
            io="supermarket.xlsx",
            engine= "openpyxl",
            sheet_name="Sales",
            skiprows=3,
            usecols="B:R",
            nrows=1000
        )
    return df

df = get_data_from_exel()

# -- header --
st.title(":material/group: Customer Dashboard",anchor="False", text_alignment="center")
st.markdown("##")


# --- Top KPIs ---

total_customer = len(df)
total_member = int((df["Customer_type"] == "Member").sum())
total_normal = int((df["Customer_type"] == "Normal").sum())
member_pct = (total_member / total_customer) * 100
avg_spend = round(df["Total"].mean(),2)
avg_rating = round(df["Rating"].mean(),1)

col1,col2,col3,col4 = st.columns(4)
with col1:
    st.metric(label="Total Customer", value=f"{total_customer}")

with col2:
    st.metric(
        label="Member Transaction",
        value=f"{total_member:,}",
        delta=f"{member_pct:.1f}% of Total",
    )

with col3:
    st.metric(label="Avg.Spend/Transaction",value=f"US ${avg_spend:,}")

with col4:
    st.metric(label="Customer Rating", value=f"{avg_rating} ⭐️")


st.divider()

# --- Baris 1 ---
left_col, right_col = st.columns(2)

with left_col:
    sales_cust_gender = (
        df.groupby(by=["Customer_type", "Gender"], as_index=False)[["Total"]].sum()
    )
    fig_cust_gender = px.bar(
        sales_cust_gender,
        x="Customer_type",
        y="Total",
        color="Gender",
        barmode="group",
        title="Sales by Customer Type & Gender",
    )
    st.plotly_chart(fig_cust_gender, width="stretch")

with right_col:
    cust_by_city = (
        df.groupby(by=["City"], as_index=False)[["Invoice ID"]].count()
    )
    fig_city = px.pie(
        cust_by_city,
        values="Invoice ID",
        names="City",
        hole=0.4,  # membuat bentuk donut chart
        title="Customer Share by City",
    )
    st.plotly_chart(fig_city, width="stretch")

# --- Baris 2 ---
left_col2, right_col2 = st.columns(2)

with left_col2:
    prod_cust = (
        df.groupby(by=["Product line", "Customer_type"], as_index=False)[["Total"]].sum()
    )
    fig_prod_cust = px.bar(
        prod_cust,
        x="Total",
        y="Product line",
        color="Customer_type",
        orientation="h",
        title="Product Preference: Member vs Normal",
    )
    st.plotly_chart(fig_prod_cust, width="stretch")

with right_col2:
    rating_prod = (
        df.groupby(by=["Product line"], as_index=False)[["Rating"]].mean().sort_values(by="Rating")
    )
    fig_rating = px.bar(
        rating_prod,
        x="Rating",
        y="Product line",
        orientation="h",
        title="Average Customer Rating by Product Line",
    )
    fig_rating.update_xaxes(range=[0, 10])
    st.plotly_chart(fig_rating, width="stretch")
