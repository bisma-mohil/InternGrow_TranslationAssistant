"""
InternGrow AI Track - Task 1: Voice-Enabled Language Translation Assistant
Streamlit UI

Run with:  streamlit run app.py
"""

import streamlit as st
from translator import translate_text, LANGUAGES

st.set_page_config(page_title="InternGrow Translation Assistant", page_icon="🌐")
st.title("🌐 InternGrow Translation Assistant")
st.caption("Task 1 - Voice-Enabled Language Translation Assistant")

lang_names = list(LANGUAGES.keys())

col1, col2 = st.columns(2)
with col1:
    source_lang = st.selectbox("Source language", lang_names, index=lang_names.index("English"))
with col2:
    target_lang = st.selectbox("Target language", lang_names, index=lang_names.index("Urdu"))

st.markdown("---")

# --- Text input & translation ---
input_text = st.text_area("Enter text to translate", height=120, placeholder="Type something...")

translated_text = ""
if st.button("Translate", type="primary"):
    if input_text.strip():
        with st.spinner("Translating..."):
            translated_text = translate_text(
                input_text, LANGUAGES[source_lang], LANGUAGES[target_lang]
            )
        st.session_state["last_translation"] = translated_text
    else:
        st.warning("Please enter some text first.")

if "last_translation" in st.session_state:
    st.text_area("Translation", value=st.session_state["last_translation"], height=120)

st.markdown("---")
st.subheader("🎙️ Voice features (Upgrade)")

tab1, tab2 = st.tabs(["Speech-to-Text (upload audio)", "Text-to-Speech (listen)"])

with tab1:
    st.write("Upload a short audio clip (WAV format works best) to transcribe it, then translate the result.")
    audio_file = st.file_uploader("Upload audio", type=["wav"])
    if audio_file is not None and st.button("Transcribe & Translate"):
        import tempfile
        from speech import speech_to_text_from_file

        with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp:
            tmp.write(audio_file.read())
            tmp_path = tmp.name

        with st.spinner("Transcribing..."):
            transcript = speech_to_text_from_file(tmp_path)
        st.write(f"**Transcript:** {transcript}")

        if transcript and not transcript.startswith("["):
            with st.spinner("Translating..."):
                result = translate_text(transcript, LANGUAGES[source_lang], LANGUAGES[target_lang])
            st.success(result)

with tab2:
    st.write("Hear the translated text spoken aloud.")
    if st.button("🔊 Speak translation"):
        text_to_speak = st.session_state.get("last_translation", "")
        if not text_to_speak:
            st.warning("Translate some text first, then come back here.")
        else:
            from speech import text_to_speech

            with st.spinner("Generating speech..."):
                audio_bytes = text_to_speech(text_to_speak, LANGUAGES[target_lang])
            st.audio(audio_bytes, format="audio/mp3")

st.markdown("---")
st.caption(
    "Note: Live microphone capture requires PyAudio + a local mic and works "
    "best when running this app on your own machine (`streamlit run app.py`), "
    "not in a hosted/cloud environment without mic access. "
    "For demos, the audio-upload path above is more reliable."
)
