import streamlit as st
import pandas as pd
import math
from pathlib import Path

import streamlit as st
from streamlit_webrtc import webrtc_streamer, WebRtcMode

st.set_page_config(page_title="Lip Reader App", layout="centered")

st.title("👄 Lip Reading Demo")
st.write("Real-time lip reading interface using Streamlit.")

# ---------------- Camera Stream ----------------
st.subheader("📸 Camera Input")

webrtc_streamer(
    key="camera",
    mode=WebRtcMode.SENDRECV,
    media_stream_constraints={"video": True, "audio": False},
)

# ---------------- Prediction Button ----------------
st.subheader("🔍 Prediction")
if st.button("Analyze"):
    st.success("Predicted word: **HELLO**")

st.info("This is a demo interface. Later you can add your AI model.")
