import streamlit as st
from deep_translator import GoogleTranslator
from gtts import gTTS
import os

# --- Page Configuration ---
st.set_page_config(
    page_title="Next-Gen AI Translation Studio",
    page_icon="🌐",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- Custom Premium UI Styling ---
st.markdown("""
    <style>
    .main-header {
        font-size: 2.6rem;
        font-weight: 800;
        background: -webkit-linear-gradient(#1E3A8A, #3B82F6);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 5px;
    }
    .sub-header {
        font-size: 1.1rem;
        color: #4B5563;
        text-align: center;
        margin-bottom: 30px;
    }
    .stTextArea textarea {
        font-size: 16px !important;
        border-radius: 12px !important;
        border: 1px solid #E5E7EB !important;
    }
    .feature-card {
        background-color: #F3F4F6;
        padding: 15px;
        border-radius: 10px;
        border-left: 5px solid #1E3A8A;
        margin-bottom: 15px;
    }
    </style>
""", unsafe_allow_html=True)

# --- Header ---
st.markdown("<div class='main-header'>🌐 Next-Gen AI Translation Studio</div>", unsafe_allow_html=True)
st.markdown("<div class='sub-header'>Advanced Language Translation Layer with Multi-Tone Speech Synthesis</div>", unsafe_allow_html=True)

# --- Languages Dictionary ---
LANGUAGES = {
    'English': 'en',
    'Spanish (Español)': 'es',
    'French (Français)': 'fr',
    'German (Deutsch)': 'de',
    'Italian (Italiano)': 'it',
    'Chinese (中文)': 'zh-CN',
    'Arabic (العربية)': 'ar',
    'Urdu (اردو)': 'ur',
    'Hindi (हिन्दी)': 'hi',
    'Japanese (日本語)': 'ja',
    'Russian (Русский)': 'ru',
    'Portuguese (Português)': 'pt'
}

# --- Audio Accent Mapping for Voice Customization ---
# Dynamic dialects to manipulate the voice tone output
ACCENTS = {
    'Default Dialect': 'com',
    'British Accent (UK)': 'co.uk',
    'American Accent (US)': 'com',
    'Australian Accent (AU)': 'com.au',
    'Indian Accent (IN)': 'co.in'
}

# --- Sidebar Controls (Enhanced Configuration Panel) ---
st.sidebar.header("🎛️ Advanced Control Panel")
st.sidebar.markdown("---")

source_lang_label = st.sidebar.selectbox("Source Language", options=["Auto Detect"] + list(LANGUAGES.keys()))
target_lang_label = st.sidebar.selectbox("Target Language", options=list(LANGUAGES.keys()), index=1)

st.sidebar.markdown("### 🔊 Voice & Tone Customization")
# Voice Tone Feature Controls
selected_accent_label = st.sidebar.selectbox("Voice Accent Tone", options=list(ACCENTS.keys()))
voice_speed = st.sidebar.radio("Voice Speed / Pace", options=["Normal", "Slow / Professional"], index=0)

st.sidebar.markdown("---")
st.sidebar.markdown("**Project Domain:** CodeAlpha AI Internship Task 1")

# --- Layout Setup ---
col1, col2 = st.columns(2, gap="large")

with col1:
    st.subheader("Source Input")
    input_text = st.text_area(
        label="Input Content Block",
        placeholder="Type or paste your content here...",
        height=230,
        label_visibility="collapsed"
    )
    
    # Live Dynamic Counters
    c_words = len(input_text.split()) if input_text.strip() else 0
    c_chars = len(input_text)
    
    stat_col1, stat_col2 = st.columns(2)
    stat_col1.caption(f"📝 **Words:** {c_words}")
    stat_col2.caption(f"🔢 **Characters:** {c_chars}")

translated_text = ""

with col2:
    st.subheader("Translated Output")
    
    if input_text.strip():
        try:
            src_lang = 'auto' if source_lang_label == "Auto Detect" else LANGUAGES[source_lang_label]
            tgt_lang = LANGUAGES[target_lang_label]
            
            translated_text = GoogleTranslator(source=src_lang, target=tgt_lang).translate(input_text)
            
            st.text_area(
                label="Output Content Block",
                value=translated_text,
                height=230,
                disabled=False,
                label_visibility="collapsed"
            )
            
        except Exception as e:
            st.error(f"Translation Error: {e}")
    else:
        st.text_area(
            label="Output Content Block",
            value="The translation layer will render text output here...",
            height=230,
            disabled=True,
            label_visibility="collapsed"
        )

# --- Interactive Action Row ---
if translated_text:
    st.markdown("---")
    act_col1, act_col2, act_col3 = st.columns([1.5, 1.5, 1.5])
    
    with act_col1:
        # Integrated Upgraded Speech Synthesis Engine
        if st.button("🔊 Synthesize Speech", use_container_width=True):
            with st.spinner("Processing Voice Engine..."):
                try:
                    tgt_lang_code = LANGUAGES[target_lang_label]
                    accent_domain = ACCENTS[selected_accent_label]
                    is_slow = True if voice_speed == "Slow / Professional" else False
                    
                    # Target voice generation using user selected accents and speeds
                    if tgt_lang_code == 'en':
                        tts = gTTS(text=translated_text, lang=tgt_lang_code, tld=accent_domain, slow=is_slow)
                    else:
                        tts = gTTS(text=translated_text, lang=tgt_lang_code, slow=is_slow)
                        
                    audio_path = "custom_tone_audio.mp3"
                    tts.save(audio_path)
                    st.audio(audio_path, format="audio/mp3")
                except Exception as tts_err:
                    st.error("Audio configuration error on current language selection matrix.")
                    
    with act_col2:
        # Native Web Clipboard Injection
        copy_js = f"""
        <script>
        function copyText() {{
            navigator.clipboard.writeText(`{translated_text}`);
            alert("Copied to clipboard successfully!");
        }}
        </script>
        <button onclick="copyText()" style="
            width: 100%;
            background-color: #1E3A8A;
            color: white;
            border: none;
            padding: 0.5rem;
            border-radius: 0.5rem;
            cursor: pointer;
            font-weight: 600;
            height: 42px;
        ">📋 Copy Text</button>
        """
        st.components.v1.html(copy_js, height=50)
        
    with act_col3:
        # Professional File Download Feature
        st.download_button(
            label="📥 Download File (.txt)",
            data=translated_text,
            file_name="translated_output.txt",
            mime="text/plain",
            use_container_width=True
        )