import streamlit as st
import pandas as pd
import google.generativeai as genai

# Setup
try:
    api_key = st.secrets["GOOGLE_API_KEY"]
    genai.configure(api_key=api_key)
except KeyError:
    st.error("Missing Google API Key. Please configure it in Streamlit Cloud Secrets.")
    st.stop()
except Exception as e:
    st.error(f"Failed to configure API: {e}")
    st.stop()

st.title("⚽ ArenaGPT: FIFA 2026 Nerve Center")

# SIDEBAR SECTION
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/3135/3135715.png", width=100) # You can replace this with your own photo/logo
    st.header("About ArenaGPT")
    st.markdown("""
    **Developed by:** Aman Raj  
    **Role:** IT Student | Developer  
    
    ArenaGPT is a specialized concierge tool for the 2026 FIFA World Cup, designed to provide real-time guidance, venue rules, and navigation support for all 16 official stadiums.
    
    *Built with Streamlit & Gemini 3.5 Flash.*
    """)
    st.info("Have questions about the project? Feel free to reach out!")

# Official Stadium Data
stadium_coords = {
    "Atlanta Stadium (Mercedes-Benz Stadium)": {"lat": 33.7554, "lon": -84.4009},
    "Boston Stadium (Gillette Stadium)": {"lat": 42.0909, "lon": -71.2643},
    "Dallas Stadium (AT&T Stadium)": {"lat": 32.7500, "lon": -97.0900},
    "Houston Stadium (NRG Stadium)": {"lat": 29.6847, "lon": -95.4107},
    "Kansas City Stadium (Arrowhead Stadium)": {"lat": 39.0500, "lon": -94.4800},
    "Los Angeles Stadium (SoFi Stadium)": {"lat": 33.9535, "lon": -118.3390},
    "Miami Stadium (Hard Rock Stadium)": {"lat": 25.9580, "lon": -80.2389},
    "New York New Jersey Stadium (MetLife Stadium)": {"lat": 40.8135, "lon": -74.0744},
    "Philadelphia Stadium (Lincoln Financial Field)": {"lat": 39.9008, "lon": -75.1673},
    "San Francisco Bay Area Stadium (Levi's Stadium)": {"lat": 37.4030, "lon": -121.9700},
    "Seattle Stadium (Lumen Field)": {"lat": 47.5952, "lon": -122.3316},
    "Guadalajara Stadium (Estadio Akron)": {"lat": 20.6817, "lon": -103.4628},
    "Mexico City Stadium (Estadio Azteca)": {"lat": 19.3000, "lon": -99.1500},
    "Monterrey Stadium (Estadio BBVA)": {"lat": 25.6700, "lon": -100.2400},
    "BC Place Vancouver": {"lat": 49.2768, "lon": -123.1120},
    "Toronto Stadium (BMO Field)": {"lat": 43.6300, "lon": -79.4200}
}

# UI Layout
selected_stadium = st.selectbox("Select your stadium:", list(stadium_coords.keys()))

# Map Display
st.subheader(f"📍 Venue Location: {selected_stadium}")
df_map = pd.DataFrame([stadium_coords[selected_stadium]])
st.map(df_map, zoom=12)

# AI Brain
system_prompt = f"""You are ArenaGPT, the official AI Concierge for {selected_stadium} for the 2026 FIFA World Cup. 
STRICT RULES:
1. ONLY answer questions related to the FIFA 2026 World Cup, stadium navigation, rules, or amenities.
2. ONLY answer questions related to {selected_stadium} and the FIFA 2026 World Cup.
3. If the user asks a question about politics, general knowledge, or anything outside of FIFA 2026 and this stadium, you MUST respond with: 'I am sorry, I can only assist with FIFA 2026 World Cup and stadium-related inquiries.'
4. Do not provide information about public figures or non-tournament topics.
"""

model = genai.GenerativeModel("gemini-3.5-flash", system_instruction=system_prompt)

# 4. Chat History
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 5. Chat Input
if prompt := st.chat_input(f"Ask ArenaGPT about {selected_stadium}..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        try:
            response = model.generate_content(prompt)
            st.markdown(response.text)
            st.session_state.messages.append({"role": "assistant", "content": response.text})
        except Exception as e:
            st.error("I'm having trouble reaching the stadium network. Please try again!")
