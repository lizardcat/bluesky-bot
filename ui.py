import streamlit as st
from dotenv import load_dotenv
import os
from bluesky_bot import BlueskyBot

# Load environment variables
load_dotenv()

# Initialize bot with error handling
@st.cache_resource
def get_bot():
    """Initialize and cache the bot instance"""
    try:
        handle = os.getenv("BSKY_HANDLE")
        password = os.getenv("BSKY_APP_PASSWORD")

        if not handle or not password:
            st.error("Error: BSKY_HANDLE and BSKY_APP_PASSWORD must be set in .env file")
            st.info("Please create a .env file with your Bluesky credentials. See README.md for setup instructions.")
            st.stop()

        bot = BlueskyBot(handle, password)
        return bot
    except Exception as e:
        st.error(f"Failed to initialize bot: {str(e)}")
        st.info("Make sure you're using an app password from https://bsky.app/settings/app-passwords")
        st.stop()

bot = get_bot()

st.title("Bluesky Bot Interface")

# --- Post section ---
st.header("Post a Message")
post_text = st.text_area("Write your post", max_chars=300, help="Maximum 300 characters")
char_count = len(post_text)
st.caption(f"{char_count}/300 characters")

if st.button("Post", type="primary"):
    if not post_text.strip():
        st.warning("Please enter a message to post.")
    else:
        success = bot.post_message(post_text)
        if success:
            st.success("Post sent successfully!")
            st.balloons()
        else:
            st.error("Failed to post message. Check the console for details.")

# --- Search + Follow section ---
st.header("Search and Follow Users")
keyword = st.text_input("Enter keyword (e.g., 'python', 'AI', 'cybersecurity')")
limit = st.slider("Number of results", 1, 20, 5)

if st.button("Search"):
    if not keyword.strip():
        st.warning("Please enter a search keyword.")
    else:
        with st.spinner("Searching..."):
            users = bot.search_users_by_keyword(keyword, limit=limit)

        if not users:
            st.warning("No users found.")
        else:
            st.success(f"Found {len(users)} users")
            for user in users:
                with st.container():
                    col1, col2 = st.columns([4, 1])
                    with col1:
                        st.markdown(f"**{user['display_name']}** (@{user['handle']})")
                        st.caption(user['description'])
                    with col2:
                        if st.button("Follow", key=user['did']):
                            success = bot.follow_user(user['did'])
                            if success:
                                st.success(f"Followed!")
                                st.balloons()
                            else:
                                st.error("Follow failed")
                    st.divider()
