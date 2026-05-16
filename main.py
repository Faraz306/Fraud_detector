import datetime
import random
import streamlit as st
import pandas as pd
import plotly.express as px

# App Configuration
st.set_page_config(page_title="Smart Cat Dashboard", page_icon="🐱", layout="wide")

st.title("🐱 Smart Kitten AI Tracker & Dashboard")
st.write("Monitor your kitten's moods, track behavior, and decode activities.")

# Initialize Session State for Data Logs
if "activity_log" not in st.session_state:
    st.session_state.activity_log = pd.DataFrame(
        columns=["Timestamp", "Activity", "Mood Translation", "Energy Level (%)"]
    )

# Sidebar: Live Input Tracking
st.sidebar.header("📊 Log Current Activity")

# Interactive Camera input for "Kitten Scanning"
picture = st.sidebar.camera_input("Scan Kitten Face")

activity = st.sidebar.selectbox(
    "What is your kitten doing?",
    ["Meowing loudly", "Purring softly", "Zooming around", "Napping", "Scratching"],
)

energy = st.sidebar.slider("Estimated Energy Level (%)", 0, 100, 50)

# AI Translation Engine Logic
translations = {
    "Meowing loudly": ["'Feed me human, immediately.'", "'Where is my red dot?!'"],
    "Purring softly": ["'I tolerate you. You may pet me.'", "'Pure engine mode activated.'"],
    "Zooming around": ["'I see ghosts in the hallway.'", "'Must run at max speed now.'"],
    "Napping": ["'Recharging battery to 100%.'", "'Do not disturb the king/queen.'"],
    "Scratching": ["'Sharpening my weapons.'", "'This couch looks better shredded.'"],
}

if st.sidebar.button("🤖 Run AI Analysis & Log"):
    current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    result = random.choice(translations[activity])

    # Add new entry to log
    new_entry = pd.DataFrame([{
        "Timestamp": current_time,
        "Activity": activity,
        "Mood Translation": result,
        "Energy Level (%)": energy
    }])
    st.session_state.activity_log = pd.concat([st.session_state.activity_log, new_entry], ignore_index=True)
    st.sidebar.success("Logged successfully!")

# Main Dashboard Layout
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("📈 Energy Level Trends")
    if not st.session_state.activity_log.empty:
        # Render a sleek line chart using Plotly
        fig = px.line(
            st.session_state.activity_log,
            x="Timestamp",
            y="Energy Level (%)",
            title="Kitten Energy Patterns Over Time",
            markers=True
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("Log some activities in the sidebar to see the live tracking chart.")

with col2:
    st.subheader("🔮 Last AI Translation")
    if not st.session_state.activity_log.empty:
        latest = st.session_state.activity_log.iloc[-1]
        st.metric(label="Detected Action", value=latest["Activity"])
        st.info(f"**AI Translation:** {latest['Mood Translation']}")
    else:
        st.warning("No data analyzed yet.")

# Data Table Display
st.subheader("📋 Historic Activity Log")
st.dataframe(st.session_state.activity_log, use_container_width=True)
