import streamlit as st
from deep_translator import GoogleTranslator
import streamlit.components.v1 as components
import json
import re

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Language Translation Tool",
    page_icon="🌍",
    layout="wide"
)

# -----------------------------
# Custom CSS
# -----------------------------
st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(135deg, #e3f2fd 0%, #f8fbff 50%, #ffffff 100%);
    }

    .main-header {
        text-align: center;
        padding: 25px;
        border-radius: 20px;
        background: linear-gradient(135deg, #1565c0, #42a5f5);
        color: white;
        margin-bottom: 30px;
        box-shadow: 0 8px 25px rgba(21, 101, 192, 0.25);
    }

    .main-title {
        font-size: 45px;
        font-weight: 800;
        margin-bottom: 8px;
    }

    .main-subtitle {
        font-size: 18px;
        opacity: 0.95;
    }

    .feature-card {
        background-color: white;
        padding: 22px;
        border-radius: 18px;
        box-shadow: 0 5px 20px rgba(0,0,0,0.08);
        border: 1px solid #e3f2fd;
        margin-bottom: 18px;
    }

    .output-card {
        background-color: #ffffff;
        padding: 22px;
        border-radius: 18px;
        box-shadow: 0 5px 20px rgba(0,0,0,0.08);
        border-left: 6px solid #1565c0;
        margin-top: 20px;
    }

    .small-info {
        color: #455a64;
        font-size: 15px;
    }

    .footer {
        text-align: center;
        color: #607d8b;
        padding: 20px;
        font-size: 15px;
    }

    div.stButton > button {
        background: linear-gradient(135deg, #1565c0, #42a5f5);
        color: white;
        border-radius: 12px;
        border: none;
        padding: 12px 24px;
        font-size: 17px;
        font-weight: 600;
        width: 100%;
        transition: 0.3s;
    }

    div.stButton > button:hover {
        background: linear-gradient(135deg, #0d47a1, #1976d2);
        color: white;
        transform: scale(1.01);
    }

    textarea {
        border-radius: 12px !important;
    }

    .stSelectbox label, .stTextArea label {
        font-weight: 600;
        color: #263238;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# -----------------------------
# Language Dictionary
# -----------------------------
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

# -----------------------------
# Roman Urdu Helper
# -----------------------------
def roman_urdu_basic_translate(text):
    """
    Basic helper for common Roman Urdu phrases.
    This is not a full AI model but improves common Roman Urdu translation.
    """

    original_text = text
    text = text.lower().strip()

    phrase_dictionary = {
        "assalam o alaikum": "peace be upon you",
        "salam": "hello",
        "aap kaise hain": "how are you",
        "ap kaise hain": "how are you",
        "tum kaise ho": "how are you",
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
        "kya haal hai": "how are you",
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

    # Direct phrase match
    if text in phrase_dictionary:
        return phrase_dictionary[text]

    # Pattern-based examples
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

    # Word-level fallback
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

    # If nothing changed, return original
    if translated.lower() == original_text.lower():
        return original_text

    return translated


# -----------------------------
# Translation Function
# -----------------------------
def translate_text(text, source_language, target_language):
    source_code = languages[source_language]
    target_code = target_languages[target_language]

    # Roman Urdu special handling
    if source_language == "Roman Urdu":
        try:
            # First try Google auto detection
            google_result = GoogleTranslator(
                source="auto",
                target="en"
            ).translate(text)

            # If Google gives useful result
            if google_result and google_result.strip().lower() != text.strip().lower():
                english_text = google_result
            else:
                english_text = roman_urdu_basic_translate(text)

        except:
            english_text = roman_urdu_basic_translate(text)

        # If target is English, return directly
        if target_code == "en":
            return english_text

        # If target is another language, translate English result to target language
        return GoogleTranslator(
            source="en",
            target=target_code
        ).translate(english_text)

    # Normal translation
    return GoogleTranslator(
        source=source_code,
        target=target_code
    ).translate(text)


# -----------------------------
# Copy Button Function
# -----------------------------
def copy_button(text):
    text_json = json.dumps(text)

    components.html(
        f"""
        <div>
            <button 
                onclick='navigator.clipboard.writeText({text_json}); 
                document.getElementById("copy-msg").innerHTML="Copied successfully!";'
                style="
                    background: linear-gradient(135deg, #2e7d32, #66bb6a);
                    color: white;
                    border: none;
                    padding: 12px 22px;
                    border-radius: 10px;
                    cursor: pointer;
                    font-size: 16px;
                    font-weight: 600;
                    margin-top: 10px;
                ">
                📋 Copy Translated Text
            </button>
            <p id="copy-msg" style="color: #2e7d32; font-weight: 600; margin-top: 8px;"></p>
        </div>
        """,
        height=90
    )


# -----------------------------
# Header
# -----------------------------
st.markdown(
    """
    <div class="main-header">
        <div class="main-title">🌍 Language Translation Tool</div>
        <div class="main-subtitle">
            Translate text between multiple languages with Roman Urdu support
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

# -----------------------------
# Session State
# -----------------------------
if "translated_text" not in st.session_state:
    st.session_state.translated_text = ""

if "history" not in st.session_state:
    st.session_state.history = []

# -----------------------------
# Main Layout
# -----------------------------
left_col, right_col = st.columns([1, 1])

with left_col:
    st.markdown('<div class="feature-card">', unsafe_allow_html=True)
    st.subheader("📝 Enter Text")

    input_text = st.text_area(
        "Type or paste your text here:",
        height=230,
        placeholder="Example: aap kaise hain"
    )

    source_language = st.selectbox(
        "Select Source Language:",
        list(languages.keys()),
        index=0
    )

    st.markdown("</div>", unsafe_allow_html=True)

with right_col:
    st.markdown('<div class="feature-card">', unsafe_allow_html=True)
    st.subheader("⚙️ Translation Settings")

    target_language = st.selectbox(
        "Select Target Language:",
        list(target_languages.keys()),
        index=list(target_languages.keys()).index("English")
    )

    st.markdown(
        """
        <p class="small-info">
        Tip: For Roman Urdu like <b>"aap kaise hain"</b>, select 
        <b>Roman Urdu</b> as the source language.
        </p>
        """,
        unsafe_allow_html=True
    )

    st.markdown("</div>", unsafe_allow_html=True)

# -----------------------------
# Translate Button
# -----------------------------
translate_clicked = st.button("🚀 Translate Text")

if translate_clicked:
    if input_text.strip() == "":
        st.warning("Please enter some text to translate.")
    else:
        try:
            with st.spinner("Translating... Please wait."):
                result = translate_text(
                    input_text,
                    source_language,
                    target_language
                )

            st.session_state.translated_text = result

            st.session_state.history.insert(
                0,
                {
                    "input": input_text,
                    "output": result,
                    "source": source_language,
                    "target": target_language
                }
            )

            st.success("Translation completed successfully!")

        except Exception as e:
            st.error("Translation failed. Please check your internet connection or try another language.")
            st.write("Error details:", e)

# -----------------------------
# Output Section
# -----------------------------
st.markdown('<div class="output-card">', unsafe_allow_html=True)
st.subheader("✅ Translated Text")

translated_output = st.text_area(
    "Output:",
    value=st.session_state.translated_text if st.session_state.translated_text else "Your translated text will appear here...",
    height=180
)

if st.session_state.translated_text:
    copy_button(st.session_state.translated_text)

st.markdown("</div>", unsafe_allow_html=True)

# -----------------------------
# Translation History
# -----------------------------
if st.session_state.history:
    st.markdown("---")
    st.subheader("📚 Translation History")

    for index, item in enumerate(st.session_state.history[:5], start=1):
        with st.expander(f"{index}. {item['source']} → {item['target']}"):
            st.write("**Input:**")
            st.write(item["input"])
            st.write("**Translation:**")
            st.write(item["output"])

# -----------------------------
# Roman Urdu Examples
# -----------------------------
st.markdown("---")

with st.expander("💡 Roman Urdu Examples You Can Test"):
    st.write("Try these examples by selecting **Roman Urdu** as source and **English** as target:")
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

# -----------------------------
# Footer
# -----------------------------
st.markdown(
    """
    <div class="footer">
        Developed by <b>CodeZulqarnain</b> as part of <b>CodeAlpha Artificial Intelligence Internship</b><br>
        Built with Python, Streamlit and deep-translator
    </div>
    """,
    unsafe_allow_html=True
)