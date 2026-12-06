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
    # --- add 'hour' colum to dataframe ---
    df["hour"] = pd.to_datetime(df["Time"],format="%H:%M:%S").dt.hour
    return df

df = get_data_from_exel()

# --- filter ---
st.title("📈 Sales Dashboard",anchor="False", text_alignment="center")
st.markdown("##")
st.text("Please select the filter:")

col1,col2,col3= st.columns([1,1,1.3],gap="small",width="stretch") #pengaturan proporsi tiap colom 1,1,1.3

with col1:
    city = st.multiselect(
        "Select the City",
        options=df["City"].unique(),
        default=df["City"].unique())

with col2:
    customer_type = st.multiselect(
        "Select the Customer Type",
        options=df["Customer_type"].unique(),
        default=df["Customer_type"].unique())

with col3:
    gender = st.multiselect(
        "Select the Gender",
        options=df["Gender"].unique(),
        default=df["Gender"].unique())

df_selection = df.query(
    "City == @city & Customer_type == @customer_type & Gender == @gender"
) 
# --- Top KPI's ---
total_sales = int(df_selection["Total"].sum())
average_rating = round(df_selection["Rating"].mean(),1) #round by 1 decimal
star_rating = "⭐️" * round(average_rating)
average_sale_by_transaction = round(df_selection["Total"].mean(),2)

kpi1,kpi2,kpi3 = st.columns([1,1,1.3])
with kpi1:
    st.subheader("Total Sales:")
    st.text(f"US $ {total_sales:,}") #dipisahkan per ribu

with kpi2:
    st.subheader("Average Rating:")
    st.text(f"{average_rating} {star_rating}")

with kpi3:
    st.subheader("Average Sale Per Transaction")
    st.text(f"US $ {average_sale_by_transaction}")


st.markdown("---") #buat garis pemisah


# --- sales by product line [bar chart] ---

sales_by_product_line = df_selection.groupby(by=["Product line"])[["Total"]].sum().sort_values(by="Total")
fig_product_sales = px.bar( #fig untuk figure
    sales_by_product_line,
    x="Total",
    y=sales_by_product_line.index, #index kategori
    orientation="h", #horizontal
    title = "<b>Sales by Product Line</b>", #css style
    color_discrete_sequence=["#0083B8"] * len(sales_by_product_line), #warna bar
    template = "plotly_white"    
)
st.plotly_chart(fig_product_sales)

# --- sales by hour ---
sales_by_hour = df_selection.groupby(by=["hour"])[["Total"]].sum().reset_index()
fig_hourly_sales= px.area(
    sales_by_hour,
    x="hour",
    y="Total",
    markers=True, #menampilkan titik
    title= "<b>Sales by hour</b>",
    color_discrete_sequence=["#0083B8"],
    template="plotly_dark",
)

# menampilkan semua angka jam agar mudah di baca
fig_hourly_sales.update_layout(
    xaxis =dict(tickmode="linear"),
    plot_bgcolor = "rgba (0,0,0,0)",
    paper_bgcolor="rgba(0,0,0,0)",
    yaxis = dict(showgrid=False),
)
fig_hourly_sales.update_traces(
    line =dict(width=3),
    marker=dict(size =8, color="#00D4FF")
)


st.plotly_chart(fig_hourly_sales, use_container_width=True)





