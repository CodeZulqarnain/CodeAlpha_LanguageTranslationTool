import streamlit as st
from deep_translator import GoogleTranslator
import streamlit.components.v1 as components
import json
import re

# ======================================================
# Page Configuration
# ======================================================
st.set_page_config(
    page_title="AI Language Translation Tool",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ======================================================
# CSS Styling Only - No Visible HTML
# ======================================================
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    .stApp {
        background:
            radial-gradient(circle at top left, rgba(59, 130, 246, 0.35), transparent 30%),
            radial-gradient(circle at top right, rgba(236, 72, 153, 0.30), transparent 30%),
            radial-gradient(circle at bottom left, rgba(20, 184, 166, 0.28), transparent 30%),
            linear-gradient(135deg, #020617 0%, #0f172a 45%, #1e1b4b 100%);
        color: #ffffff;
    }

    [data-testid="stHeader"] {
        background: rgba(0, 0, 0, 0);
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
        max-width: 1200px;
    }

    h1 {
        font-size: 3.2rem !important;
        font-weight: 900 !important;
        letter-spacing: -1.5px !important;
        text-align: center !important;
        background: linear-gradient(90deg, #38bdf8, #a78bfa, #f472b6);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        padding-bottom: 10px;
    }

    h2, h3 {
        color: #ffffff !important;
        font-weight: 800 !important;
    }

    p, label, span {
        color: #e5e7eb !important;
    }

    div[data-testid="stCaptionContainer"] p {
        text-align: center;
        color: #cbd5e1 !important;
        font-size: 1.05rem;
    }

    div[data-testid="stMetric"] {
        background: rgba(255, 255, 255, 0.10);
        padding: 20px;
        border-radius: 22px;
        border: 1px solid rgba(255, 255, 255, 0.15);
        box-shadow: 0 16px 40px rgba(0, 0, 0, 0.25);
        backdrop-filter: blur(14px);
    }

    div[data-testid="stMetric"] label {
        color: #cbd5e1 !important;
        font-weight: 700 !important;
    }

    div[data-testid="stMetricValue"] {
        color: #ffffff !important;
        font-weight: 900 !important;
    }

    section[data-testid="stSidebar"] {
        background: #0f172a;
    }

    .stTextArea textarea {
        background: rgba(15, 23, 42, 0.88) !important;
        color: #f8fafc !important;
        border: 1px solid rgba(148, 163, 184, 0.35) !important;
        border-radius: 18px !important;
        font-size: 16px !important;
        box-shadow: inset 0 0 0 1px rgba(255,255,255,0.04);
    }

    .stTextArea textarea:focus {
        border: 1px solid rgba(56, 189, 248, 0.9) !important;
        box-shadow: 0 0 0 4px rgba(56, 189, 248, 0.16) !important;
    }

    div[data-baseweb="select"] > div {
        background: rgba(15, 23, 42, 0.88) !important;
        color: white !important;
        border: 1px solid rgba(148, 163, 184, 0.35) !important;
        border-radius: 16px !important;
        min-height: 48px;
    }

    div[data-baseweb="select"] span {
        color: white !important;
    }

    label {
        font-weight: 800 !important;
        color: #f8fafc !important;
    }

    .stButton > button {
        border: none;
        border-radius: 16px;
        padding: 0.85rem 1.1rem;
        font-size: 16px;
        font-weight: 900;
        color: white;
        background: linear-gradient(135deg, #2563eb, #7c3aed, #db2777);
        box-shadow: 0 16px 38px rgba(124, 58, 237, 0.38);
        transition: all 0.25s ease;
    }

    .stButton > button:hover {
        transform: translateY(-2px) scale(1.01);
        box-shadow: 0 22px 48px rgba(124, 58, 237, 0.55);
        color: white;
    }

    .stDownloadButton > button {
        border: none;
        border-radius: 16px;
        padding: 0.85rem 1.1rem;
        font-size: 16px;
        font-weight: 900;
        color: white;
        background: linear-gradient(135deg, #059669, #14b8a6);
        box-shadow: 0 16px 38px rgba(20, 184, 166, 0.32);
        transition: all 0.25s ease;
    }

    .stDownloadButton > button:hover {
        transform: translateY(-2px);
        color: white;
    }

    div[data-testid="stExpander"] {
        background: rgba(255, 255, 255, 0.10);
        border-radius: 18px;
        border: 1px solid rgba(255, 255, 255, 0.14);
        overflow: hidden;
    }

    div[data-testid="stExpander"] summary {
        color: #ffffff !important;
        font-weight: 800;
    }

    .stAlert {
        border-radius: 16px;
    }

    hr {
        border-color: rgba(255,255,255,0.15);
    }

    code {
        color: #bae6fd !important;
    }

    @media screen and (max-width: 768px) {
        h1 {
            font-size: 2.2rem !important;
        }
    }
    </style>
    """,
    unsafe_allow_html=True
)

# ======================================================
# Languages
# ======================================================
languages = {
    "Auto Detect": "auto",
    "Roman Urdu": "roman_urdu",
    "English": "en",
    "Urdu": "ur",
    "Hindi": "hi",
    "Arabic": "ar",
    "Spanish": "es",
    "French": "fr",
    "German": "de",
    "Italian": "it",
    "Portuguese": "pt",
    "Russian": "ru",
    "Chinese Simplified": "zh-CN",
    "Japanese": "ja",
    "Korean": "ko",
    "Turkish": "tr",
    "Bengali": "bn",
    "Tamil": "ta",
    "Telugu": "te",
    "Marathi": "mr",
    "Gujarati": "gu",
    "Punjabi": "pa"
}

target_languages = {
    key: value for key, value in languages.items()
    if key not in ["Auto Detect", "Roman Urdu"]
}

# ======================================================
# Roman Urdu Helper
# ======================================================
def roman_urdu_basic_translate(text):
    original_text = text
    text = text.lower().strip()

    phrase_dictionary = {
        "assalam o alaikum": "peace be upon you",
        "salam": "hello",
        "hello": "hello",
        "aap kaise hain": "how are you",
        "ap kaise hain": "how are you",
        "tum kaise ho": "how are you",
        "kya haal hai": "how are you",
        "main theek hoon": "I am fine",
        "mein theek hoon": "I am fine",
        "mai theek hoon": "I am fine",
        "me theek hoon": "I am fine",
        "shukriya": "thank you",
        "bohat shukriya": "thank you very much",
        "mujhe pani chahiye": "I need water",
        "mujhe khana chahiye": "I need food",
        "mujhe madad chahiye": "I need help",
        "aap ka naam kya hai": "what is your name",
        "ap ka naam kya hai": "what is your name",
        "mera naam": "my name is",
        "sab theek hai": "everything is fine",
        "main ghar ja raha hoon": "I am going home",
        "mein ghar ja raha hoon": "I am going home",
        "mujhe samajh nahi aaya": "I did not understand",
        "mujhe samaj nahi aya": "I did not understand",
        "ye kya hai": "what is this",
        "yeh kya hai": "what is this",
        "kahan ho": "where are you",
        "aap kahan hain": "where are you",
        "ap kahan hain": "where are you",
        "main busy hoon": "I am busy",
        "mein busy hoon": "I am busy",
        "kal milte hain": "see you tomorrow",
        "phir milte hain": "see you again",
        "allah hafiz": "goodbye",
        "khuda hafiz": "goodbye"
    }

    if text in phrase_dictionary:
        return phrase_dictionary[text]

    match = re.match(r"mera naam (.+) hai", text)
    if match:
        name = match.group(1).strip().title()
        return f"My name is {name}"

    match = re.match(r"mujhe (.+) chahiye", text)
    if match:
        item = match.group(1).strip()
        return f"I need {item}"

    match = re.match(r"main (.+) ja raha hoon", text)
    if match:
        place = match.group(1).strip()
        return f"I am going to {place}"

    match = re.match(r"mein (.+) ja raha hoon", text)
    if match:
        place = match.group(1).strip()
        return f"I am going to {place}"

    word_dictionary = {
        "main": "I",
        "mein": "I",
        "mai": "I",
        "mujhe": "I need",
        "tum": "you",
        "aap": "you",
        "ap": "you",
        "kaise": "how",
        "kese": "how",
        "kesay": "how",
        "kaisay": "how",
        "hain": "are",
        "ho": "are",
        "theek": "fine",
        "thik": "fine",
        "naam": "name",
        "kya": "what",
        "kia": "what",
        "hai": "is",
        "mera": "my",
        "meri": "my",
        "pani": "water",
        "khana": "food",
        "ghar": "home",
        "school": "school",
        "college": "college",
        "madad": "help",
        "chahiye": "needed",
        "nahi": "not",
        "acha": "good",
        "achha": "good",
        "bohat": "very",
        "bahut": "very",
        "shukriya": "thank you",
        "kal": "tomorrow",
        "aaj": "today",
        "abhi": "now",
        "kahan": "where",
        "kyun": "why",
        "kab": "when",
        "kon": "who",
        "kaun": "who"
    }

    words = text.split()
    translated_words = []

    for word in words:
        clean_word = re.sub(r"[^a-zA-Z]", "", word)
        translated_words.append(word_dictionary.get(clean_word, word))

    translated = " ".join(translated_words)

    if translated.lower() == original_text.lower():
        return original_text

    return translated

# ======================================================
# Translation Function
# ======================================================
def translate_text(text, source_language, target_language):
    source_code = languages[source_language]
    target_code = target_languages[target_language]

    if source_language == "Roman Urdu":
        try:
            google_result = GoogleTranslator(
                source="auto",
                target="en"
            ).translate(text)

            if google_result and google_result.strip().lower() != text.strip().lower():
                english_text = google_result
            else:
                english_text = roman_urdu_basic_translate(text)

        except Exception:
            english_text = roman_urdu_basic_translate(text)

        if target_code == "en":
            return english_text

        return GoogleTranslator(
            source="en",
            target=target_code
        ).translate(english_text)

    return GoogleTranslator(
        source=source_code,
        target=target_code
    ).translate(text)

# ======================================================
# Copy Button
# ======================================================
def copy_button(text):
    safe_text = json.dumps(text)

    components.html(
        f"""
        <button 
            onclick='navigator.clipboard.writeText({safe_text});
            document.getElementById("msg").innerHTML="Copied successfully!";'
            style="
                width: 100%;
                background: linear-gradient(135deg, #16a34a, #14b8a6);
                color: white;
                border: none;
                padding: 14px 18px;
                border-radius: 16px;
                cursor: pointer;
                font-size: 16px;
                font-weight: 800;
                box-shadow: 0 14px 32px rgba(20,184,166,0.28);
            ">
            📋 Copy Translated Text
        </button>
        <p id="msg" style="
            color: #86efac;
            font-size: 14px;
            font-weight: 700;
            margin-top: 10px;
            text-align: center;
            font-family: Arial;
        "></p>
        """,
        height=90
    )

# ======================================================
# Session State
# ======================================================
if "translated_text" not in st.session_state:
    st.session_state.translated_text = ""

if "history" not in st.session_state:
    st.session_state.history = []

if "input_text" not in st.session_state:
    st.session_state.input_text = ""

def clear_text():
    st.session_state.input_text = ""
    st.session_state.translated_text = ""

# ======================================================
# Header
# ======================================================
st.title("🌍 AI Language Translation Tool")

st.caption(
    "A modern, professional translation web app built with Python, Streamlit, and AI-powered translation."
)

st.write("")

# ======================================================
# Feature Metrics
# ======================================================
metric_col1, metric_col2, metric_col3, metric_col4 = st.columns(4)

with metric_col1:
    st.metric("⚡ Speed", "Fast")

with metric_col2:
    st.metric("🌐 Languages", "20+")

with metric_col3:
    st.metric("🇵🇰 Roman Urdu", "Supported")

with metric_col4:
    st.metric("📋 Copy", "Enabled")

st.write("")
st.divider()

# ======================================================
# Main UI
# ======================================================
left_col, right_col = st.columns(2, gap="large")

with left_col:
    st.subheader("📝 Input Text")

    input_text = st.text_area(
        "Write or paste your text here",
        height=260,
        placeholder="Example: aap kaise hain",
        key="input_text"
    )

    source_language = st.selectbox(
        "Select Source Language",
        list(languages.keys()),
        index=0
    )

    st.info(
        f"Characters typed: {len(st.session_state.input_text)}\n\n"
        "Tip: For text like 'aap kaise hain', select Roman Urdu."
    )

with right_col:
    st.subheader("🎯 Translation Output")

    target_language = st.selectbox(
        "Select Target Language",
        list(target_languages.keys()),
        index=list(target_languages.keys()).index("English")
    )

    st.text_area(
        "Translated result",
        value=st.session_state.translated_text if st.session_state.translated_text else "Your translated text will appear here...",
        height=260
    )

    if st.session_state.translated_text:
        st.success("Translation completed successfully!")

# ======================================================
# Action Buttons
# ======================================================
st.write("")

button_col1, button_col2, button_col3 = st.columns([2, 1, 1], gap="medium")

with button_col1:
    translate_clicked = st.button("🚀 Translate Text", use_container_width=True)

with button_col2:
    st.button("🧹 Clear", use_container_width=True, on_click=clear_text)

with button_col3:
    st.download_button(
        label="⬇️ Download",
        data=st.session_state.translated_text if st.session_state.translated_text else "No translation available yet.",
        file_name="translated_text.txt",
        mime="text/plain",
        use_container_width=True,
        disabled=False if st.session_state.translated_text else True
    )

# ======================================================
# Translation Logic
# ======================================================
if translate_clicked:
    if st.session_state.input_text.strip() == "":
        st.warning("Please enter text before translating.")
    else:
        try:
            with st.spinner("Translating your text..."):
                result = translate_text(
                    st.session_state.input_text,
                    source_language,
                    target_language
                )

            st.session_state.translated_text = result

            st.session_state.history.insert(
                0,
                {
                    "input": st.session_state.input_text,
                    "output": result,
                    "source": source_language,
                    "target": target_language
                }
            )

            st.rerun()

        except Exception as e:
            st.error("Translation failed. Please check your internet connection and try again.")
            st.write("Error details:", e)

# ======================================================
# Copy Button
# ======================================================
if st.session_state.translated_text:
    st.write("")
    copy_col1, copy_col2, copy_col3 = st.columns([1, 2, 1])
    with copy_col2:
        copy_button(st.session_state.translated_text)

# ======================================================
# Roman Urdu Examples
# ======================================================
st.write("")
with st.expander("💡 Roman Urdu Examples You Can Test"):
    st.write("Select **Roman Urdu** as source language and **English** as target language.")
    st.code(
        """
aap kaise hain
mera naam ali hai
mujhe pani chahiye
mujhe madad chahiye
main ghar ja raha hoon
shukriya
allah hafiz
        """
    )

# ======================================================
# Translation History
# ======================================================
if st.session_state.history:
    st.write("")
    st.subheader("📚 Recent Translation History")

    for index, item in enumerate(st.session_state.history[:5], start=1):
        with st.expander(f"{index}. {item['source']} → {item['target']}"):
            st.write("**Input Text:**")
            st.write(item["input"])
            st.write("**Translated Text:**")
            st.write(item["output"])

# ======================================================
# Footer
# ======================================================
st.divider()

st.caption(
    "Developed by **Zulqarnain Mohi ud Din** as part of the **CodeAlpha Artificial Intelligence Internship** | "
    "Source Code at: **CodeZulqarnain**"
)
