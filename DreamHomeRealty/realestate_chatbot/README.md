# DreamHome Realty — Single Page Streamlit App

## Setup (sirf 3 steps)

1. Dependencies install karein:
   ```
   pip install -r requirements.txt
   ```

2. `.env` file open karein aur apni Groq API key daalein:
   ```
   GROQ_API_KEY=your_actual_key_here
   ```
   (Free key yahan se milegi: https://console.groq.com/keys)

3. App run karein:
   ```
   streamlit run app.py
   ```

## Features
- Sab kuch ek hi landing page par (Home, Features, Properties, About, Contact) — navbar links smooth scroll karte hain.
- Bottom-right corner mein fixed chatbot icon (💬) — scroll karne par bhi apni jagah par hi rehta hai.
- Icon click karne se chat window khulti hai, jahan input aur AI ka output dono usi window mein dikhte hain.
- Groq API (Llama 3.3 70B) se powered chatbot, real estate queries ka jawab deta hai.
