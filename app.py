import streamlit as st
import pywhatkit
import pandas as pd
import time

# ============================================
# PAGE SETTINGS
# ============================================

st.set_page_config(
    page_title="Spotify Bot",
    page_icon="🎵",
    layout="centered"
)

# ============================================
# TITLE
# ============================================

st.title("🎵 Spotify Bot")
st.write("Search and play songs online")

# ============================================
# LOAD DATASET
# ============================================

try:
    data = pd.read_csv("spotify_voice_bot_dataset.csv")

    st.subheader("Dataset Preview")
    st.dataframe(data.head())

except:
    st.warning("Dataset file not found")

# ============================================
# SONG SEARCH
# ============================================

song = st.text_input("Enter Song Name")

# ============================================
# PLAY SONG BUTTON
# ============================================

if st.button("▶ Play Song"):

    if song != "":

        st.success(f"Playing {song}")

        with st.spinner("Opening song..."):
            time.sleep(2)

        pywhatkit.playonyt(song)

    else:

        st.error("Please enter song name")

# ============================================
# SIDEBAR
# ============================================

st.sidebar.title("Commands")

st.sidebar.write("• Open Spotify")
st.sidebar.write("• Play Music")
st.sidebar.write("• Pause Music")
st.sidebar.write("• Next Song")
st.sidebar.write("• Previous Song")
st.sidebar.write("• Volume Up")
st.sidebar.write("• Volume Down")
st.sidebar.write("• Search Song")

# ============================================
# FOOTER
# ============================================

st.markdown("---")
st.write("Developed using Python + Streamlit")