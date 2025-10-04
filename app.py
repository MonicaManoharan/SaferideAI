import streamlit as st
from PIL import Image
import os

# Import local utils
from auth import login, logout
from detector import detect_objects
from db import log_detection, get_recent_detections
from alerts import send_alert
from chatbot import chatbot_reply

# ------------------------------
# 🎨 Streamlit Page Config
# ------------------------------
st.set_page_config(
    page_title="SafeRide AI",
    page_icon="🛵",
    layout="wide"
)

# ------------------------------
# 🔐 Login System
# ------------------------------
if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False

if not st.session_state["logged_in"]:
    st.title("🛡️ SafeRide AI – Login Required")
    login()
    st.stop()  # Prevent rest of the app loading

# If logged in → show app
st.sidebar.success(f"✅ Logged in as {st.session_state['username']} ({st.session_state['role']})")
logout()

# ------------------------------
# 📌 Sidebar Navigation
# ------------------------------
menu = ["Detection", "Database Logs", "Emergency Chatbot", "About"]
choice = st.sidebar.radio("📂 Navigate", menu)

# ------------------------------
# 🚦 Detection Section
# ------------------------------
if choice == "Detection":
    st.subheader("🚦 Helmet & Accident Detection")

    uploaded_file = st.file_uploader("📤 Upload an image", type=["jpg", "jpeg", "png"])
    if uploaded_file:
        img = Image.open(uploaded_file)
        st.image(img, caption="Uploaded Image", use_column_width=True)

        # Run YOLO detection
        results = detect_objects("best.pt", uploaded_file)

        if results:
            for obj in results:
                class_name = obj["class"]
                confidence = obj["confidence"]

                st.success(f"✅ Detected: {class_name} ({confidence:.2f})")

                # Log in DB
                log_detection(class_name, confidence, uploaded_file.name)

                # Trigger alert if risky
                send_alert(class_name, confidence)

# ------------------------------
# 📊 Database Logs Section
# ------------------------------
elif choice == "Database Logs":
    if st.session_state["role"] in ["Admin", "Police"]:
        st.subheader("📊 Detection History (from SQL Server)")
        df = get_recent_detections(20)
        if not df.empty:
            st.dataframe(df)
        else:
            st.warning("No records found in database.")
    else:
        st.error("🚫 You don’t have permission to view logs.")

# ------------------------------
# 💬 Emergency Chatbot Section
# ------------------------------
elif choice == "Emergency Chatbot":
    st.subheader("🤖 SafeRide AI Emergency Chatbot")

    user_input = st.text_input("Ask me anything (e.g., 'What to do after an accident?')")
    if user_input:
        response = chatbot_reply(user_input)
        st.info(response)

# ------------------------------
# ℹ️ About Section
# ------------------------------
elif choice == "About":
    st.subheader("📘 About SafeRide AI")
    st.markdown("""
    SafeRide AI is an **Intelligent Road Safety Monitoring System** 🚦  

    Features:
    - 🪖 Helmet detection  
    - 🚨 Accident detection  
    - 📊 Logs detections in SQL Server  
    - 📲 Sends Telegram real-time alerts  
    - 🤖 Emergency chatbot for guidance  
    - 🔐 Secure login system with roles  
    """)
