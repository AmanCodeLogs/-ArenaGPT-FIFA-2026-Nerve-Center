# ⚽ ArenaGPT: FIFA 2026 Nerve Center

ArenaGPT is a premium, specialized AI Concierge tool designed for the **2026 FIFA World Cup**. Powered by Google's **Gemini 3.5 Flash** model and built using **Streamlit**, it provides real-time guidance, venue rules, location mapping, and navigation support for all 16 official tournament stadiums across the United States, Mexico, and Canada.

---

## 🌟 Key Features

- **Interactive Map Navigation:** View precise geographic locations for all 16 official FIFA 2026 stadiums.
- **Context-Aware AI Concierge:** A custom-trained assistant configured with strict context boundaries to only answer queries about the chosen stadium and FIFA 2026 guidelines.
- **Interactive Chat Interface:** Ask questions about stadium rules, transit, seating, amenities, and matches, and receive instant, structured responses.
- **Session-based Chat History:** Follow-up questions are supported with persistent conversation history within the session.

---

## 🛠️ Technology Stack

- **Framework:** [Streamlit](https://streamlit.io/) (v1.59.2) - For the rapid deployment of the interactive UI.
- **AI Core:** [Google Generative AI SDK](https://github.com/google/generative-ai-python) (v0.8.6) - Utilizing the **Gemini 3.5 Flash** model.
- **Data & Mapping:** [Pandas](https://pandas.pydata.org/) (v3.0.3) - For geographic coordinate processing.

---

## 📁 Repository Structure

```text
arenagpt/
├── .streamlit/
│   └── secrets.toml      # Local configuration for secret keys (API keys)
├── app.py                # Main application script (well-documented)
├── requirements.txt      # Project dependencies
└── README.md             # Project documentation (this file)
```

---

## 🚀 Getting Started

Follow these instructions to set up and run the project locally.

### 📋 Prerequisites

Ensure you have **Python 3.9+** installed on your system.

### 🔧 Installation

1. **Clone the repository or navigate to your project directory:**
   ```bash
   cd arenagpt
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv .venv
   ```

3. **Activate the virtual environment:**
   - **On Windows (PowerShell):**
     ```powershell
     .venv\Scripts\Activate.ps1
     ```
   - **On Windows (Command Prompt):**
     ```cmd
     .venv\Scripts\activate.bat
     ```
   - **On macOS/Linux:**
     ```bash
     source .venv/bin/activate
     ```

4. **Install the dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

---

## 🔑 Configuration

ArenaGPT requires a Google Gemini API key to operate. 

1. Create a `.streamlit/secrets.toml` file in the root of the project (if it doesn't already exist):
   ```ini
   GOOGLE_API_KEY = "YOUR_GEMINI_API_KEY"
   ```
2. Replace `"YOUR_GEMINI_API_KEY"` with your official Google AI Studio API key. You can obtain one from the [Google AI Studio Console](https://aistudio.google.com/).

---

## 🎮 Running the Application

Once configured, launch the Streamlit application using:

```bash
streamlit run app.py
```

The application will launch in your default web browser at `http://localhost:8501`.

---

## 🔒 Safety & Boundary Constraints

ArenaGPT runs with strict AI behavior directives to prevent off-topic conversations. It is programmed to:
1. **Only** answer questions related to the FIFA 2026 World Cup, stadium navigation, rules, or amenities.
2. **Only** answer questions related to the currently selected stadium.
3. Reject queries related to politics, general knowledge, public figures, or non-tournament topics with a polite standard disclaimer: *"I am sorry, I can only assist with FIFA 2026 World Cup and stadium-related inquiries."*

---

## 👤 Developer Profile

- **Developer:** Aman Raj
- **Role:** IT Student | Developer
- **Purpose:** Built as a smart venue concierge prototype for World Cup fans.
