# import os
# import streamlit as st
# from dotenv import load_dotenv
# from groq import Groq

# # ----------------------------------------------------------------------------
# # SETUP
# # ----------------------------------------------------------------------------
# load_dotenv()
# GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")

# st.set_page_config(
#     page_title="DreamHome Reality | Find Your Perfect Home",
#     page_icon="🏡",
#     layout="wide",
#     initial_sidebar_state="collapsed",
# )

# if "messages" not in st.session_state:
#     st.session_state.messages = [
#         {
#             "role": "assistant",
#             "content": "Hello! 👋 I'm your Global Real Estate Assistant. "
#                        "Ask me anything about properties, buying, selling, renting, "
#                        "prices, locations, or market trends — anywhere in the world. "
#                        "How can I help you today?",
#         }
#     ]
# if "chat_open" not in st.session_state:
#     st.session_state.chat_open = False


# def toggle_chat():
#     st.session_state.chat_open = not st.session_state.chat_open


# def get_bot_reply(user_text: str) -> str:
#     if not GROQ_API_KEY:
#         return ("⚠️ GROQ_API_KEY not found. Please open the `.env` file and add "
#                  "`GROQ_API_KEY=your_key_here`, then restart the app.")
#     try:
#         client = Groq(api_key=GROQ_API_KEY)
#         history = [
#             {"role": "system", "content": (
#                 "You are 'DreamHome Assistant', a real estate expert chatbot for a "
#                 "global real estate platform called DreamHome Realty. "
#                 "STRICT RULE: You must ONLY answer questions related to real estate "
#                 "anywhere in the world — topics such as buying, selling, renting, "
#                 "property prices, mortgages, locations, neighborhoods, market trends, "
#                 "legal/documentation basics, property investment, home staging, "
#                 "construction/architecture as it relates to real estate, and similar. "
#                 "If the user asks about ANYTHING unrelated to real estate (e.g. coding, "
#                 "general knowledge, entertainment, sports, politics, recipes, etc.), "
#                 "politely decline and say you can only help with real estate related "
#                 "questions, then invite them to ask a property-related question instead. "
#                 "Do not answer unrelated questions even partially. Keep answers concise, "
#                 "friendly, and professional. Respond in the same language the user writes in."
#             )}
#         ]
#         history.extend(
#             {"role": m["role"], "content": m["content"]}
#             for m in st.session_state.messages
#         )
#         history.append({"role": "user", "content": user_text})

#         completion = client.chat.completions.create(
#             model="llama-3.3-70b-versatile",
#             messages=history,
#             temperature=0.5,
#             max_tokens=600,
#         )
#         return completion.choices[0].message.content
#     except Exception as e:
#         return f"⚠️ Something went wrong: {e}"


# # ----------------------------------------------------------------------------
# # STYLES
# # ----------------------------------------------------------------------------
# st.markdown(
#     """
#     <style>
#     #MainMenu, footer, header {visibility: hidden;}
#     .block-container {padding-top: 0rem; padding-bottom: 0rem; max-width: 100%;}
#     html, body, [class*="css"] {
#         font-family: 'Poppins', 'Segoe UI', sans-serif;
#     }

#     /* ---------- NAVBAR ---------- */
#     .navbar {
#         position: sticky;
#         top: 0;
#         z-index: 999;
#         display: flex;
#         justify-content: space-between;
#         align-items: center;
#         padding: 18px 60px;
#         background: rgba(11, 22, 33, 0.9);
#         backdrop-filter: blur(12px);
#         box-shadow: 0 2px 24px rgba(0,0,0,0.3);
#         border-bottom: 1px solid rgba(201, 162, 90, 0.25);
#     }
#     .navbar .logo {
#         font-size: 25px;
#         font-weight: 800;
#         color: #fff;
#         letter-spacing: 0.5px;
#     }
#     .navbar .logo span {color: #c9a25a;}
#     .nav-links a {
#         color: #e8ecef;
#         text-decoration: none;
#         margin-left: 34px;
#         font-weight: 500;
#         font-size: 14.5px;
#         letter-spacing: 0.3px;
#         transition: color 0.2s ease;
#     }
#     .nav-links a:hover {color: #c9a25a;}

#     /* ---------- HERO ---------- */
#     .hero {
#         background: linear-gradient(135deg, #0b1621 0%, #16324a 55%, #0e2233 100%);
#         padding: 110px 60px 120px 60px;
#         text-align: center;
#         color: white;
#         position: relative;
#         overflow: hidden;
#     }
#     .hero h1 {
#         font-size: 52px;
#         font-weight: 800;
#         margin-bottom: 18px;
#         line-height: 1.2;
#         text-shadow: 0 4px 20px rgba(0,0,0,0.35);
#     }
#     .hero h1 span {color: #c9a25a;}
#     .hero p {
#         font-size: 18px;
#         max-width: 640px;
#         margin: 0 auto 30px auto;
#         color: #cfd8e0;
#         opacity: 0.95;
#     }
#     .hero-badge {
#         display: inline-block;
#         background: rgba(201, 162, 90, 0.15);
#         color: #e9d6ad;
#         padding: 8px 22px;
#         border-radius: 30px;
#         font-size: 13.5px;
#         font-weight: 600;
#         letter-spacing: 0.4px;
#         margin-bottom: 22px;
#         border: 1px solid rgba(201, 162, 90, 0.4);
#     }

#     /* ---------- SECTIONS ---------- */
#     .section {
#         padding: 75px 60px;
#     }
#     .section-light {background: #f6f7f9;}
#     .section-dark {background: #0e1b27; color: #f1f1f1;}
#     .section-title {
#         font-size: 34px;
#         font-weight: 800;
#         text-align: center;
#         margin-bottom: 10px;
#         color: inherit;
#     }
#     .section-light .section-title {color: #102a3c;}
#     .section-sub {
#         text-align: center;
#         color: #8a8f96;
#         margin-bottom: 48px;
#         font-size: 15.5px;
#     }

#     /* ---------- CARDS ---------- */
#     .card-grid {
#         display: grid;
#         grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
#         gap: 26px;
#     }
#     .feature-card {
#         background: white;
#         border-radius: 16px;
#         padding: 32px 24px;
#         box-shadow: 0 8px 24px rgba(16,42,60,0.06);
#         transition: transform 0.25s ease, box-shadow 0.25s ease;
#         border: 1px solid #e9ebee;
#         border-top: 3px solid #c9a25a;
#     }
#     .feature-card:hover {
#         transform: translateY(-8px);
#         box-shadow: 0 18px 40px rgba(16,42,60,0.14);
#     }
#     .feature-card .icon {font-size: 36px; margin-bottom: 14px;}
#     .feature-card h3 {font-size: 18.5px; margin-bottom: 8px; color: #102a3c;}
#     .feature-card p {font-size: 14.5px; color: #707880; line-height: 1.6;}

#     .property-card {
#         border-radius: 16px;
#         overflow: hidden;
#         background: #142a3b;
#         box-shadow: 0 12px 30px rgba(0,0,0,0.35);
#         transition: transform 0.25s ease;
#         border: 1px solid rgba(201,162,90,0.18);
#     }
#     .property-card:hover {transform: translateY(-6px);}
#     .property-img {
#         height: 190px;
#         display: flex;
#         align-items: center;
#         justify-content: center;
#         font-size: 58px;
#     }
#     .property-body {padding: 20px;}
#     .property-body h4 {color: #fff; font-size: 17.5px; margin-bottom: 6px;}
#     .property-body .price {color: #c9a25a; font-weight: 700; font-size: 16.5px; margin-bottom: 6px;}
#     .property-body .loc {color: #9fb1bf; font-size: 13.5px;}

#     .footer {
#         background: #081420;
#         color: #8a99a6;
#         text-align: center;
#         padding: 30px;
#         font-size: 13.5px;
#         border-top: 1px solid rgba(201,162,90,0.15);
#     }

#     /* ---------- FLOATING CHAT ICON ---------- */
#     div[data-testid="stButton"] button[kind="primary"] {
#         position: fixed !important;
#         bottom: 28px;
#         right: 28px;
#         z-index: 9999;
#         width: 64px;
#         height: 64px;
#         border-radius: 50% !important;
#         background: linear-gradient(135deg, #c9a25a, #16324a) !important;
#         color: white !important;
#         font-size: 27px !important;
#         box-shadow: 0 8px 24px rgba(201,162,90,0.5) !important;
#         border: none !important;
#         animation: pulse 2.2s infinite;
#     }
#     @keyframes pulse {
#         0% {box-shadow: 0 0 0 0 rgba(201,162,90,0.5);}
#         70% {box-shadow: 0 0 0 16px rgba(201,162,90,0);}
#         100% {box-shadow: 0 0 0 0 rgba(201,162,90,0);}
#     }

#     /* Fixed chat window container (targets st.container(key="chat_window")) */
#     .st-key-chat_window {
#         position: fixed !important;
#         bottom: 105px;
#         right: 28px;
#         width: 370px;
#         max-height: 520px;
#         background: #0e1b27;
#         border-radius: 18px;
#         box-shadow: 0 20px 60px rgba(0,0,0,0.5);
#         z-index: 9998;
#         padding: 14px 14px 8px 14px;
#         border: 1px solid rgba(201,162,90,0.3);
#         overflow-y: auto;
#     }
#     .chat-header {
#         color: #e9d6ad;
#         font-weight: 700;
#         font-size: 16px;
#         padding-bottom: 8px;
#         border-bottom: 1px solid rgba(201,162,90,0.25);
#         margin-bottom: 8px;
#     }
#     .chat-bubble-user {
#         background: linear-gradient(135deg, #c9a25a, #a9803f);
#         color: #0e1b27;
#         padding: 9px 14px;
#         border-radius: 14px 14px 2px 14px;
#         margin: 6px 0;
#         max-width: 85%;
#         margin-left: auto;
#         font-size: 14px;
#         font-weight: 500;
#     }
#     .chat-bubble-bot {
#         background: #1c3346;
#         color: #f1f1f1;
#         padding: 9px 14px;
#         border-radius: 14px 14px 14px 2px;
#         margin: 6px 0;
#         max-width: 85%;
#         font-size: 14px;
#     }
#     </style>
#     """,
#     unsafe_allow_html=True,
# )

# # ----------------------------------------------------------------------------
# # NAVBAR
# # ----------------------------------------------------------------------------
# st.markdown(
#     """
#     <div class="navbar">
#         <div class="logo">Dream<span>Home</span> Realty</div>
#         <div class="nav-links">
#             <a href="#home">Home</a>
#             <a href="#features">Features</a>
#             <a href="#properties">Properties</a>
#             <a href="#about">About</a>
#             <a href="#contact">Contact</a>
#         </div>
#     </div>
#     """,
#     unsafe_allow_html=True,
# )

# # ----------------------------------------------------------------------------
# # HERO
# # ----------------------------------------------------------------------------
# st.markdown(
#     """
#     <div class="hero" id="home">
#         <div class="hero-badge">🏆 Your Trusted Global Property Partner</div>
#         <h1>Find Your <span>Dream Home</span><br>Anywhere in the World</h1>
#         <p>Buy, sell, or rent with confidence — our AI assistant is available 24/7
#         to help with all your real estate needs. Click the chat icon in the
#         corner to start a conversation right now!</p>
#     </div>
#     """,
#     unsafe_allow_html=True,
# )

# # ----------------------------------------------------------------------------
# # FEATURES
# # ----------------------------------------------------------------------------
# st.markdown('<div class="section section-light" id="features">', unsafe_allow_html=True)
# st.markdown('<div class="section-title">Why Choose Us</div>', unsafe_allow_html=True)
# st.markdown('<div class="section-sub">We make property hunting simple, fast, and stress-free</div>', unsafe_allow_html=True)
# st.markdown(
#     """
#     <div class="card-grid">
#         <div class="feature-card">
#             <div class="icon">🤖</div>
#             <h3>AI Chat Assistant</h3>
#             <p>A 24/7 chatbot that instantly answers your real estate questions.</p>
#         </div>
#         <div class="feature-card">
#             <div class="icon">🏘️</div>
#             <h3>Verified Listings</h3>
#             <p>Only 100% verified and trustworthy properties make it to our list.</p>
#         </div>
#         <div class="feature-card">
#             <div class="icon">💰</div>
#             <h3>Best Price Guarantee</h3>
#             <p>The best deals on the market, delivered straight to your screen.</p>
#         </div>
#         <div class="feature-card">
#             <div class="icon">📍</div>
#             <h3>Prime Locations</h3>
#             <p>Options in the city's best and safest neighborhoods, worldwide.</p>
#         </div>
#     </div>
#     """,
#     unsafe_allow_html=True,
# )
# st.markdown("</div>", unsafe_allow_html=True)

# # ----------------------------------------------------------------------------
# # PROPERTIES
# # ----------------------------------------------------------------------------
# st.markdown('<div class="section section-dark" id="properties">', unsafe_allow_html=True)
# st.markdown('<div class="section-title" style="color:#fff;">Featured Properties</div>', unsafe_allow_html=True)
# st.markdown('<div class="section-sub">Take a look at some of our finest listings</div>', unsafe_allow_html=True)
# st.markdown(
#     """
#     <div class="card-grid">
#         <div class="property-card">
#             <div class="property-img" style="background:linear-gradient(135deg,#c9a25a,#a9803f);">🏠</div>
#             <div class="property-body">
#                 <h4>Luxury Villa</h4>
#                 <div class="price">$ 450,000</div>
#                 <div class="loc">📍 Beverly Hills, USA</div>
#             </div>
#         </div>
#         <div class="property-card">
#             <div class="property-img" style="background:linear-gradient(135deg,#16324a,#0b1621);">🏢</div>
#             <div class="property-body">
#                 <h4>Modern Apartment</h4>
#                 <div class="price">$ 180,000</div>
#                 <div class="loc">📍 London, UK</div>
#             </div>
#         </div>
#         <div class="property-card">
#             <div class="property-img" style="background:linear-gradient(135deg,#9fb1bf,#c9a25a);">🏡</div>
#             <div class="property-body">
#                 <h4>Family Home</h4>
#                 <div class="price">$ 290,000</div>
#                 <div class="loc">📍 Dubai, UAE</div>
#             </div>
#         </div>
#     </div>
#     """,
#     unsafe_allow_html=True,
# )
# st.markdown("</div>", unsafe_allow_html=True)

# # ----------------------------------------------------------------------------
# # ABOUT
# # ----------------------------------------------------------------------------
# st.markdown('<div class="section section-light" id="about">', unsafe_allow_html=True)
# st.markdown('<div class="section-title">About Us</div>', unsafe_allow_html=True)
# st.markdown(
#     """
#     <p style="max-width:800px; margin:0 auto; text-align:center; color:#666; font-size:16px; line-height:1.8;">
#     DreamHome Realty has been helping thousands of families around the world find
#     their perfect home for over 10 years. Our mission is to make the real estate
#     process simple, transparent, and stress-free — whether you're buying, selling,
#     or renting, anywhere on the globe.
#     </p>
#     """,
#     unsafe_allow_html=True,
# )
# st.markdown("</div>", unsafe_allow_html=True)

# # ----------------------------------------------------------------------------
# # CONTACT + FOOTER
# # ----------------------------------------------------------------------------
# st.markdown('<div class="section section-dark" id="contact">', unsafe_allow_html=True)
# st.markdown('<div class="section-title" style="color:#fff;">Get In Touch</div>', unsafe_allow_html=True)
# st.markdown(
#     """
#     <p style="text-align:center; color:#bbb; font-size:16px;">
#     📧 info@dreamhomerealty.com &nbsp; | &nbsp; 📞 +1 234 567 8900 &nbsp; | &nbsp; 🌍 Worldwide
#     </p>
#     <p style="text-align:center; color:#888; margin-top:10px;">
#     Or click the chat icon in the bottom-right corner to talk to us directly!
#     </p>
#     """,
#     unsafe_allow_html=True,
# )
# st.markdown("</div>", unsafe_allow_html=True)

# st.markdown(
#     """
#     <div class="footer">© 2026 DreamHome Realty. All rights reserved.</div>
#     """,
#     unsafe_allow_html=True,
# )

# # ----------------------------------------------------------------------------
# # FLOATING CHAT ICON + WINDOW (fixed position, stays put while scrolling)
# # ----------------------------------------------------------------------------
# st.button("💬", key="chat_toggle_btn", on_click=toggle_chat, type="primary")

# if st.session_state.chat_open:
#     with st.container(key="chat_window"):
#         st.markdown('<div class="chat-header">🏡 DreamHome Assistant</div>', unsafe_allow_html=True)

#         chat_html = ""
#         for msg in st.session_state.messages:
#             css_class = "chat-bubble-user" if msg["role"] == "user" else "chat-bubble-bot"
#             chat_html += f'<div class="{css_class}">{msg["content"]}</div>'
#         st.markdown(chat_html, unsafe_allow_html=True)

#         user_input = st.chat_input("Ask a real estate question...", key="chat_input_box")
#         if user_input:
#             st.session_state.messages.append({"role": "user", "content": user_input})
#             reply = get_bot_reply(user_input)
#             st.session_state.messages.append({"role": "assistant", "content": reply})



import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

# ----------------------------------------------------------------------------
# SETUP
# ----------------------------------------------------------------------------
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")

st.set_page_config(
    page_title="DreamHome Assistant",
    page_icon="🏡",
    layout="centered",
    initial_sidebar_state="collapsed",
)

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Hello! 👋 I'm your **DreamHome Assistant**.\n\nAsk me anything about properties — buying, selling, renting, prices, locations, or market trends anywhere in the world. How can I help you today?",
        }
    ]


def get_bot_reply(user_text: str) -> str:
    if not GROQ_API_KEY:
        return ("⚠️ **GROQ_API_KEY not found.**\n\n"
                "Please create a `.env` file and add:\n```\nGROQ_API_KEY=your_key_here\n```\nThen restart the app.")
    try:
        client = Groq(api_key=GROQ_API_KEY)
        history = [
            {"role": "system", "content": (
                "You are 'DreamHome Assistant', a real estate expert chatbot for a "
                "global real estate platform called DreamHome Realty. "
                "STRICT RULE: Only answer questions related to real estate anywhere "
                "in the world — buying, selling, renting, property prices, mortgages, "
                "locations, neighborhoods, market trends, legal/documentation basics, "
                "property investment, home staging, construction/architecture as it "
                "relates to real estate. "
                "If the user asks about ANYTHING unrelated to real estate, politely "
                "decline and invite them to ask a property question instead. "
                "Keep answers concise, friendly, and professional. "
                "Respond in the same language the user writes in."
            )}
        ]
        history.extend(
            {"role": m["role"], "content": m["content"]}
            for m in st.session_state.messages
        )
        history.append({"role": "user", "content": user_text})

        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=history,
            temperature=0.5,
            max_tokens=600,
        )
        return completion.choices[0].message.content
    except Exception as e:
        return f"⚠️ Something went wrong: {e}"


# ----------------------------------------------------------------------------
# STYLES
# ----------------------------------------------------------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

/* ── Reset & Base ── */
#MainMenu, footer, header { visibility: hidden; }
html, body, [class*="css"] {
    font-family: 'Inter', 'Segoe UI', sans-serif;
}
.block-container {
    padding-top: 2rem !important;
    padding-bottom: 2rem !important;
    max-width: 760px !important;
}

/* ── Page background ── */
.stApp {
    background: linear-gradient(145deg, #0b1621 0%, #112233 60%, #0e2233 100%);
    min-height: 100vh;
}

/* ── Header Card ── */
.chat-header-card {
    background: linear-gradient(135deg, #c9a25a 0%, #e8c97a 50%, #c9a25a 100%);
    border-radius: 20px 20px 0 0;
    padding: 22px 28px;
    display: flex;
    align-items: center;
    gap: 14px;
}
.chat-header-card .avatar {
    width: 52px; height: 52px;
    background: rgba(0,0,0,0.2);
    border-radius: 50%;
    display: flex; align-items: center; justify-content: center;
    font-size: 26px;
}
.chat-header-card .info h2 {
    margin: 0; color: #0e1b27;
    font-size: 18px; font-weight: 700;
}
.chat-header-card .info p {
    margin: 2px 0 0 0; color: #3a2a0a;
    font-size: 12.5px; opacity: 0.85;
}
.online-dot {
    width: 9px; height: 9px;
    background: #2ecc71;
    border-radius: 50%;
    display: inline-block;
    margin-right: 5px;
    box-shadow: 0 0 6px #2ecc71;
}

/* ── Chat Body ── */
.chat-body {
    background: #0f1f2e;
    border-left: 1px solid rgba(201,162,90,0.2);
    border-right: 1px solid rgba(201,162,90,0.2);
    padding: 20px 22px;
    min-height: 60px;
}

/* ── Chat Input Area ── */
.stChatInput > div {
    background: #ffffff !important;
    border: 2px solid rgba(201,162,90,0.6) !important;
    border-radius: 0 0 20px 20px !important;
    padding: 6px 10px !important;
}
.stChatInput textarea,
.stChatInput textarea:focus,
[data-testid="stChatInput"] textarea,
[data-baseweb="textarea"] textarea,
[data-testid="stChatInputTextArea"],
.stChatInput * {
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
    font-size: 14.5px !important;
    background: #ffffff !important;
    caret-color: #000000 !important;
}
.stChatInput textarea::placeholder,
[data-testid="stChatInput"] textarea::placeholder {
    color: #888888 !important;
    -webkit-text-fill-color: #888888 !important;
}

/* ── Message bubbles ── */
[data-testid="stChatMessage"] {
    background: transparent !important;
    border: none !important;
    padding: 4px 0 !important;
}

/* User bubble */
[data-testid="stChatMessage"]:has([data-testid="stChatMessageContent"]):nth-child(even) {
    flex-direction: row-reverse;
}

/* ── Streamlit chat avatar tweaks ── */
[data-testid="stChatMessageAvatarUser"] {
    background: linear-gradient(135deg, #c9a25a, #a9803f) !important;
    border-radius: 50% !important;
}
[data-testid="stChatMessageAvatarAssistant"] {
    background: #1c3346 !important;
    border-radius: 50% !important;
}

/* ── Custom message content ── */
[data-testid="stChatMessageContent"] p,
[data-testid="stChatMessageContent"] li,
[data-testid="stChatMessageContent"] span,
[data-testid="stChatMessageContent"] div {
    font-size: 14.5px !important;
    line-height: 1.65 !important;
    color: #f0ece0 !important;
}
[data-testid="stChatMessageContent"] {
    border-radius: 14px !important;
    color: #f0ece0 !important;
}

/* ── Force all markdown text inside chat to be visible ── */
.stChatMessage p,
.stChatMessage span,
.stChatMessage li,
.stChatMessage div,
.stChatMessage strong,
.stChatMessage em {
    color: #f0ece0 !important;
}

/* ── Streamlit's own dark-mode markdown override ── */
[data-baseweb] p { color: #f0ece0 !important; }
.stMarkdown p { color: #f0ece0 !important; }

/* ── Footer strip ── */
.chat-footer-strip {
    text-align: center;
    color: rgba(201,162,90,0.45);
    font-size: 11.5px;
    padding: 10px 0 4px 0;
    letter-spacing: 0.3px;
}

/* ── Spinner override ── */
.stSpinner > div { border-top-color: #c9a25a !important; }

/* ── Clear button ── */
.stButton button {
    background: transparent !important;
    border: 1px solid rgba(201,162,90,0.35) !important;
    color: #c9a25a !important;
    font-size: 12px !important;
    padding: 4px 14px !important;
    border-radius: 20px !important;
    transition: all 0.2s ease !important;
}
.stButton button:hover {
    background: rgba(201,162,90,0.12) !important;
    border-color: #c9a25a !important;
}
</style>
""", unsafe_allow_html=True)

# ----------------------------------------------------------------------------
# HEADER
# ----------------------------------------------------------------------------
st.markdown("""
<div class="chat-header-card">
    <div class="avatar">🏡</div>
    <div class="info">
        <h2>DreamHome Assistant</h2>
        <p><span class="online-dot"></span>Online · Global Real Estate Expert</p>
    </div>
</div>
<div class="chat-body"></div>
""", unsafe_allow_html=True)

# ----------------------------------------------------------------------------
# MESSAGES
# ----------------------------------------------------------------------------
for msg in st.session_state.messages:
    with st.chat_message(msg["role"], avatar="🏡" if msg["role"] == "assistant" else "👤"):
        st.markdown(msg["content"])

# ----------------------------------------------------------------------------
# INPUT
# ----------------------------------------------------------------------------
user_input = st.chat_input("Ask about properties, prices, locations…")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user", avatar="👤"):
        st.markdown(user_input)

    with st.chat_message("assistant", avatar="🏡"):
        with st.spinner(""):
            reply = get_bot_reply(user_input)
        st.markdown(reply)

    st.session_state.messages.append({"role": "assistant", "content": reply})

# ----------------------------------------------------------------------------
# FOOTER
# ----------------------------------------------------------------------------
st.markdown('<div class="chat-footer-strip">🏡 DreamHome Realty · Powered by AI</div>', unsafe_allow_html=True)

col1, col2, col3 = st.columns([3, 1, 3])
with col2:
    if st.button("🗑 Clear"):
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": "Hello! 👋 I'm your **DreamHome Assistant**.\n\nAsk me anything about properties — buying, selling, renting, prices, locations, or market trends anywhere in the world. How can I help you today?",
            }
        ]
        st.rerun()
#             st.rerun()
