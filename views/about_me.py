import streamlit as st
from form.contact import contact_form


@st.dialog("Contact Me")
def show_contact_form():
    contact_form()

# --- page config ---
st.set_page_config(
    page_title="about_me",
    layout="centered"
)

# --- Hero section ---

col1, col2 = st.columns(2,gap="small",vertical_alignment="center")

with col1:
    st.image("assets/hai.png",width=230)
with col2:
    st.title("Terry Arya", anchor=False)
    st.write(
        "Junior high school teacher, tech antusiasm, data-driven decision maker"
    )
    if st.button("✉️ Contact Me"):
        show_contact_form()


# --- Experience and Qualification ---
st.write('\n')
st.subheader('Experience and Qualification',anchor=False)
st.write(
    '''
    - 7 Years Experience extracting actionable insigh from data
    - Strong hand-on experience on Python and Google Sheet
    - Good understanding of statistical principles and their respective applications
    - Excellent team-player and displaying a strong sense of initiative on tasks

'''
)

# --- Skills ---
st.write('\n')
st.subheader('Hard Skills',anchor=False)
st.write(
    '''
    - Programing: Python (Streamlit,Pandas),SQL
    - Data Visualization: Data Studio, Google Sheet, Plotly
    - Modeling : Logistic regression, Linier regression, decision tree
    - Databases : MySQL
'''
)







