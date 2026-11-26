import re
from gtts import gTTS

def clean_text_for_speech(text: str) -> str:
    """Removes markdown symbols like asterisks, hashes, and formatting so TTS reads natural speech."""
    if not text:
        return ""
    # Remove markdown bold/italics asterisks, underscores, hashes, and backticks
    cleaned = re.sub(r'[*_#`~]', '', text)
    # Remove markdown list bullets at start of lines
    cleaned = re.sub(r'^\s*[-+]\s+', '', cleaned, flags=re.MULTILINE)
    # Replace multiple spaces/newlines with a single space
    cleaned = re.sub(r'\s+', ' ', cleaned).strip()
    return cleaned

def generate_voice(
        text,
        language,
        filename
):
    spoken_text = clean_text_for_speech(text)
    if not spoken_text:
        spoken_text = "Attention passengers."

    tts = gTTS(
        text=spoken_text,
        lang=language
    )

    tts.save(filename)

    return filename
