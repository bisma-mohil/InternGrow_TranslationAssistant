# InternGrow_TranslationAssistant

**InternGrow AI Track — Task 1: Voice-Enabled Language Translation Assistant**

A responsive UI for translating text between languages, with added
Text-to-Speech (TTS) and Speech-to-Text (STT) support.

## Features

- Enter text, pick source/target language, get instant translation
  (via `deep-translator`, free, no API key needed).
- **Upgrade — voice features**:
  - **Speech-to-Text**: upload an audio clip and have it transcribed, then
    automatically translated.
  - **Text-to-Speech**: listen to the translated text spoken aloud.

## Project Structure

```
InternGrow_TranslationAssistant/
├── app.py           # Streamlit UI (entry point)
├── translator.py     # Core translation logic
├── speech.py          # STT + TTS logic (upgrade feature)
├── requirements.txt
└── README.md
```

## Setup

```bash
# 1. Create a virtual environment (recommended)
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt
```

**Note on PyAudio (needed only for live microphone capture):**
- macOS: `brew install portaudio` before `pip install pyaudio`
- Linux: `sudo apt-get install portaudio19-dev` before `pip install pyaudio`
- Windows: usually installs fine directly via pip

If you don't need live mic capture, you can skip `pyaudio` — the app's
"upload audio file" path for Speech-to-Text still works without it.

## Run

```bash
streamlit run app.py
```

Opens at `http://localhost:8501`.

You can also test the translation logic directly:

```bash
python translator.py
```

## How to Demo the Voice Features

1. **TTS**: Translate any text, then go to the "Text-to-Speech" tab and
   click "Speak translation" to hear it.
2. **STT**: Record a short WAV clip of yourself speaking (e.g. using your
   phone's voice recorder app, exported as WAV, or Audacity), upload it
   in the "Speech-to-Text" tab, and it will transcribe + translate it.

## Submission Checklist (per InternGrow instructions)

- [ ] Push this code to a GitHub repo named `InternGrow_TranslationAssistant`
- [ ] Record a short video demo showing text translation + TTS + STT
- [ ] Post the video on LinkedIn, tagging @InternGrow, with the GitHub repo link
- [ ] Submit the repo + video links via the official Submission Form in your WhatsApp group
