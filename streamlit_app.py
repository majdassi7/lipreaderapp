import streamlit as st
import pandas as pd
import math
from pathlib import Path

import streamlit as st
from streamlit_webrtc import webrtc_streamer, WebRtcMode
from pathlib import Path

# ---------------- Page Config ----------------
st.set_page_config(page_title="Lip Reader App", layout="centered", page_icon="👄")

# ---------------- Session State ----------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "mode" not in st.session_state:
    st.session_state.mode = None  # "camera" or "upload"

# ---------------- Login Page ----------------
if not st.session_state.logged_in:
    st.markdown(
        """
        <div style="background-color:#f0f2f6;padding:10px;border-radius:10px">
        <h2 style="color:#4B0082;text-align:center;">🔐 Login / Sign Up</h2>
        </div>
        """, unsafe_allow_html=True
    )
    
    username = st.text_input("Username", placeholder="Enter your username")
    password = st.text_input("Password", type="password", placeholder="Enter your password")
    
    if st.button("Login"):
        if username and password:
            st.session_state.logged_in = True
            st.success(f"Welcome {username}!")
            st.experimental_rerun()
        else:
            st.error("Please enter both username and password.")
    
    st.write("---")
    st.markdown(
        "Don't have an account? [Sign Up Here](https://streamlit.io/)", 
        unsafe_allow_html=True
    )

# ---------------- Main App Page ----------------
else:
    st.markdown(
        "<h1 style='text-align:center;color:#4B0082'>👄 Lip Reading Demo</h1>", 
        unsafe_allow_html=True
    )
    st.write("Real-time lip reading interface using Streamlit.")
    
    # ---------------- Mode Selection ----------------
    st.subheader("Choose Input Mode")
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("🎥 Use Camera"):
            st.session_state.mode = "camera"
    with col2:
        if st.button("📁 Upload Video"):
            st.session_state.mode = "upload"
    
    st.write("---")
    
    # ---------------- Camera Mode ----------------
    if st.session_state.mode == "camera":
        st.subheader("📸 Camera Input")
        webrtc_streamer(
            key="camera",
            mode=WebRtcMode.SENDRECV,
            media_stream_constraints={"video": True, "audio": False},
        )
    
    # ---------------- Upload Mode ----------------
    elif st.session_state.mode == "upload":
        st.subheader("📁 Upload Video")
        uploaded_file = st.file_uploader("Choose a video file", type=["mp4", "mov", "avi"])
        if uploaded_file:
            st.video(uploaded_file)
            st.success("Video loaded! Click Analyze to predict.")
    
    # ---------------- Prediction ----------------
    st.subheader("🔍 Prediction")
    if st.button("Analyze"):
        st.success("Predicted word: **HELLO**")
    
    st.info("This is a demo interface. Later you can add your AI model inside camera or video upload handling.")
