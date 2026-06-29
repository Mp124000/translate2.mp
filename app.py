# import streamlit as st
# from deep_translator import GoogleTranslator

# st.title("Translate")

# text = st.text_input("Enter your text")

# languages = {
#     "English": "en",
#     "فارسی": "fa",
#     "العربية": "ar",
#     "Français": "fr",
#     "Deutsch": "de",
#     "Español": "es",
#     "Italiano": "it",
#     "Português": "pt",
#     "Русский": "ru",
#     "Türkçe": "tr",
#     "中文 (简体)": "zh-CN",
#     "中文 (繁體)": "zh-TW",
#     "日本語": "ja",
#     "한국어": "ko",
#     "हिन्दी": "hi",
#     "اردو": "ur",
#     "বাংলা": "bn",
#     "தமிழ்": "ta",
#     "తెలుగు": "te",
#     "मराठी": "mr",
#     "ગુજરાતી": "gu",
#     "ਪੰਜਾਬੀ": "pa",
#     "മലയാളം": "ml",
#     "ಕನ್ನಡ": "kn",
#     "ଓଡ଼ିଆ": "or",
#     "नेपाली": "ne",
#     "සිංහල": "si",
#     "ไทย": "th",
#     "Tiếng Việt": "vi",
#     "Bahasa Indonesia": "id",
#     "Bahasa Melayu": "ms",
#     "Filipino": "tl",
#     "Nederlands": "nl",
#     "Polski": "pl",
#     "Čeština": "cs",
#     "Slovenčina": "sk",
#     "Slovenščina": "sl",
#     "Magyar": "hu",
#     "Română": "ro",
#     "Български": "bg",
#     "Українська": "uk",
#     "Беларуская": "be",
#     "Hrvatski": "hr",
#     "Српски": "sr",
#     "Bosanski": "bs",
#     "Македонски": "mk",
#     "Shqip": "sq",
#     "Ελληνικά": "el",
#     "Svenska": "sv",
#     "Norsk": "no",
#     "Dansk": "da",
#     "Suomi": "fi",
#     "Íslenska": "is",
#     "Eesti": "et",
#     "Latviešu": "lv",
#     "Lietuvių": "lt",
#     "Gaeilge": "ga",
#     "Malti": "mt",
#     "Afrikaans": "af",
#     "Kiswahili": "sw",
#     "Zulu": "zu",
#     "Xhosa": "xh",
#     "Yorùbá": "yo",
#     "Igbo": "ig",
#     "Hausa": "ha",
#     "Amharic": "am",
#     "Somali": "so",
#     "Kinyarwanda": "rw",
#     "Azərbaycan": "az",
#     "Қазақ": "kk",
#     "Oʻzbek": "uz",
#     "Türkmen": "tk",
#     "Кыргызча": "ky",
#     "Тоҷикӣ": "tg",
#     "Монгол": "mn",
#     "ქართული": "ka",
#     "Հայերեն": "hy",
#     "עברית": "iw",
#     "Latin": "la",
#     "Esperanto": "eo",
#     "Lëtzebuergesch": "lb",
#     "Català": "ca",
#     "Galego": "gl",
#     "Euskara": "eu",
#     "Cymraeg": "cy",
#     "Maori": "mi",
#     "Samoan": "sm",
#     "Hawaiian": "haw",
#     "Lao": "lo",
#     "Khmer": "km",
#     "Myanmar": "my"
# }

# selected_language = st.selectbox(
#     "Choose the target language",
#     list(languages.keys())
# )

# target = languages[selected_language]

# fa=GoogleTranslator(
#     source="auto",
#     target=target
# ).translate(text)
# if st.button("Show translation"):
#     if text:
#         st.markdown(fa)



import streamlit as st
from deep_translator import GoogleTranslator
import edge_tts
import asyncio
import tempfile
import os

st.title("🌍 Translate + Edge TTS Voice")

text = st.text_input("Enter your text")

languages = {
    "English": "en",
    "فارسی": "fa",
    "العربية": "ar",
    "Français": "fr",
    "Deutsch": "de",
    "Español": "es",
    "Türkçe": "tr",
    "日本語": "ja",
    "한국어": "ko"
}

VOICE_MAP = {
    "en": "en-US-AriaNeural",
    "fa": "fa-IR-FaridNeural",
    "ar": "ar-SA-ZariyahNeural",
    "fr": "fr-FR-DeniseNeural",
    "de": "de-DE-KatjaNeural",
    "es": "es-ES-ElviraNeural",
    "tr": "tr-TR-AhmetNeural",
    "ja": "ja-JP-NanamiNeural",
    "ko": "ko-KR-SunHiNeural"
}

selected_language = st.selectbox("Choose language", list(languages.keys()))
target = languages[selected_language]

translated_text = ""

if text:
    translated_text = GoogleTranslator(
        source="auto",
        target=target
    ).translate(text)

if st.button("Show translation"):
    st.write(translated_text)

# 🎤 EDGE TTS
if st.button("🔊 Speak with Edge TTS"):

    if not translated_text:
        st.warning("No text!")
        st.stop()

    async def generate_audio():
        voice = VOICE_MAP.get(target, "en-US-AriaNeural")

        # فایل موقت
        tmp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
        output_path = tmp_file.name
        tmp_file.close()

        communicate = edge_tts.Communicate(
            text=translated_text,
            voice=voice
        )

        await communicate.save(output_path)
        return output_path

    # اجرا کردن async در Streamlit
    output_file = asyncio.run(generate_audio())

    # پخش
    with open(output_file, "rb") as f:
        audio_bytes = f.read()

    st.audio(audio_bytes, format="audio/mp3")

    # دانلود
    st.download_button(
        "📥 Download Voice",
        audio_bytes,
        file_name="speech.mp3",
        mime="audio/mp3"
    )
