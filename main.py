import streamlit as st
import pandas as pd

# --- page config ---
st.set_page_config(
    page_title="sales_dashboard",
    layout="wide"
)

# --- page setup ---
about_page = st.Page(
    page= "views/about_me.py",
    title= "About Me",
    icon= ":material/account_circle:",
    default= True,
)

project_1_page = st.Page(
    page= "views/sales_dashboard.py",
    title= "Sales Dashboard",
    icon= ":material/bar_chart:",
)

project_2_page = st.Page(
    page= "views/chat_bot.py",
    title= "Chat Bot",
    icon= ":material/smart_toy:", 
)

project_3_page = st.Page(
    page= "views/customer_dashboard.py",
    title= "Customer Dashboard",
    icon= ":material/groups:",
)

# -- navigation setup [without section]--
#pg = st.navigation(pages=[about_page,project_1_page,project_2_page])

# -- navigation setup [with section]--
pg = st.navigation({
    "Info" : [about_page],
    "Projects" : [project_1_page, project_3_page, project_2_page],
})

# --- logo on all pages---
st.logo("assets/tjo.png")
st.sidebar.text("made with ❤️ by Terry") #memunculkan logo control+command+space


# -- run navigation --
pg.run()

