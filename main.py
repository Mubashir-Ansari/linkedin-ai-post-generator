import streamlit as st
from few_shot import FewShotPosts
from post_generator import generate_post
import gspread
from oauth2client.service_account import ServiceAccountCredentials
import os
from dotenv import load_dotenv

load_dotenv()
# Google Sheets setup from .env
SCOPE = os.getenv("GOOGLE_SCOPE").split(",")
CREDENTIALS_FILE = os.getenv("GOOGLE_CREDENTIALS_FILE")
SPREADSHEET_NAME = os.getenv("GOOGLE_SPREADSHEET_NAME")
WORKSHEET_NAME = os.getenv("GOOGLE_WORKSHEET_NAME")

# Constants for user options
LENGTH_OPTIONS = ["Short", "Medium", "Long"]
LANGUAGE_OPTIONS = ["English"]

def authenticate_google_sheets():
    creds = ServiceAccountCredentials.from_json_keyfile_name(CREDENTIALS_FILE, SCOPE)
    client = gspread.authorize(creds)
    return client

def publish_to_google_sheets(post, tag, status="Approval Needed"):
    try:
        client = authenticate_google_sheets()
        sheet = client.open(SPREADSHEET_NAME).worksheet(WORKSHEET_NAME)
        # Append row: [post, tag, status]
        sheet.append_row([post, tag, status])
        return True
    except Exception as e:
        st.error(f"Failed to publish to Google Sheets: {str(e)}")
        return False

def main():
    st.subheader("LinkedIn Post Generator🚀")

    # Initialize few-shot posts handler
    few_shot_posts = FewShotPosts()
    available_topics = few_shot_posts.get_tags()

    # Create columns for dropdowns
    col1, col2, col3 = st.columns(3)

    with col1:
        selected_topic = st.selectbox("Topic", options=available_topics)

    with col2:
        selected_length = st.selectbox("Length", options=LENGTH_OPTIONS)

    with col3:
        selected_language = st.selectbox("Language", options=LANGUAGE_OPTIONS)

    # Generate button - changes text after first generation, hidden during publishing
    if 'publishing' not in st.session_state or not st.session_state.publishing:
        button_text = "Generate Again" if 'generated_post' in st.session_state else "Generate"
        if st.button(button_text):
            generated_post = generate_post(selected_length, selected_language, selected_topic)
            st.session_state.generated_post = generated_post
            st.session_state.selected_topic = selected_topic

    # Display post if generated
    if 'generated_post' in st.session_state:
        st.write(st.session_state.generated_post)

    # Publish button - only enabled if post is generated and not currently publishing
    if 'generated_post' in st.session_state and ('publishing' not in st.session_state or not st.session_state.publishing):
        if st.button("Publish to Google Sheets for Approval"):
            st.session_state.publishing = True  # Set flag immediately
            with st.spinner("Publishing to Google Sheets..."):
                success = publish_to_google_sheets(st.session_state.generated_post, st.session_state.selected_topic)
            st.session_state.publishing = False
            if success:
                st.success("Post published to Google Sheets for approval!")

if __name__ == "__main__":
    main()