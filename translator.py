"""
InternGrow AI Track - Task 1: Voice-Enabled Language Translation Assistant

Core translation logic using deep-translator (wraps Google Translate,
free, no API key required).
"""

from deep_translator import GoogleTranslator

# A curated set of common languages -> language codes for the dropdowns.
# (deep-translator supports many more; see GoogleTranslator().get_supported_languages())
LANGUAGES = {
    "English": "en",
    "Urdu": "ur",
    "Hindi": "hi",
    "Arabic": "ar",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Chinese (Simplified)": "zh-CN",
    "Japanese": "ja",
    "Korean": "ko",
    "Russian": "ru",
    "Portuguese": "pt",
    "Turkish": "tr",
    "Italian": "it",
    "Bengali": "bn",
}


def translate_text(text: str, source_lang_code: str, target_lang_code: str) -> str:
    """Translate `text` from source_lang_code to target_lang_code."""
    if not text or not text.strip():
        return ""
    translator = GoogleTranslator(source=source_lang_code, target=target_lang_code)
    return translator.translate(text)


if __name__ == "__main__":
    sample = "Hello, how are you doing today?"
    result = translate_text(sample, "en", "ur")
    print(f"Original: {sample}")
    print(f"Translated: {result}")
