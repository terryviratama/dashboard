import streamlit as st
import re
import requests

WEBHOOK_LINK = st.secrets["WEBHOOK_LINK"]

def is_valid_email(email):
    #basic regex pattern for email validation
    email_pattern = r"[a-zA-Z0-9.!#$%&'*+/=?^_`{|}~-]+@[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?(?:\.[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?)*"  
    return re.match(email_pattern,email) is not None


def contact_form():
    with st.form("contact form"):
        name = st.text_input("First Name")
        email = st.text_input("Your Email")
        message = st.text_input("Your Message")
        submit_button = st.form_submit_button("Submit")

        if submit_button:
            if not WEBHOOK_LINK:
                st.error("email service is not set up, please try again latter")
                st.stop()

            if not name:
                st.error("Isi nama dulu bro", icon="😒")
                st.stop()
            if not is_valid_email(email):
                st.error("Isi email yg bener napa", icon="😴")
                st.stop()
            if not message:
                st.error("Pesannya apa bro",icon="💬")
                st.stop()
        
        #prepare the data payload and send to the webhook url
            data = {"email" : email, "name" : name, "message" : message }
            response = requests.post(WEBHOOK_LINK,json=data)

            if response.status_code == 200:
                st.success("Your massage has been sent successfully")
            else:
                st.error("there was an error sending your message")
                 

    