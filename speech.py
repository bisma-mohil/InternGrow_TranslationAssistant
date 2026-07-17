"""
InternGrow AI Track - Task 1: Translation Assistant - UPGRADE FEATURE
Speech-to-Text (STT) and Text-to-Speech (TTS) capabilities.

- STT: SpeechRecognition library (captures mic audio, sends to Google's
  free speech recognition API for transcription)
- TTS: gTTS (Google Text-to-Speech) - generates an audio file that can be
  played back or downloaded

Note: SpeechRecognition's microphone capture needs PyAudio, which requires
system-level audio libraries (e.g. `portaudio`). On Streamlit Cloud/servers
without a mic, prefer the "upload audio file" path shown below instead of
live mic capture.
"""

import io
import tempfile
import os

import speech_recognition as sr
from gtts import gTTS


def speech_to_text_from_file(audio_file_path: str, language: str = "en-US") -> str:
    """Transcribe speech from an audio file (wav/aiff/flac) to text."""
    recognizer = sr.Recognizer()
    with sr.AudioFile(audio_file_path) as source:
        audio_data = recognizer.record(source)
    try:
        return recognizer.recognize_google(audio_data, language=language)
    except sr.UnknownValueError:
        return "[Could not understand audio]"
    except sr.RequestError as e:
        return f"[Speech recognition service error: {e}]"


def speech_to_text_from_mic(language: str = "en-US", timeout: int = 5) -> str:
    """Capture audio directly from the microphone and transcribe it.
    Only works in a local environment with a working microphone + PyAudio installed.
    """
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        audio_data = recognizer.listen(source, timeout=timeout)
    try:
        return recognizer.recognize_google(audio_data, language=language)
    except sr.UnknownValueError:
        return "[Could not understand audio]"
    except sr.RequestError as e:
        return f"[Speech recognition service error: {e}]"


def text_to_speech(text: str, lang_code: str = "en") -> bytes:
    """Convert text to speech and return the audio as MP3 bytes."""
    tts = gTTS(text=text, lang=lang_code)
    buf = io.BytesIO()
    tts.write_to_fp(buf)
    buf.seek(0)
    return buf.read()


if __name__ == "__main__":
    # Quick TTS demo: generates a spoken version of a sample sentence
    audio_bytes = text_to_speech("Hello, this is a test of the text to speech system.", "en")
    with open("sample_output.mp3", "wb") as f:
        f.write(audio_bytes)
    print("Saved sample_output.mp3")
