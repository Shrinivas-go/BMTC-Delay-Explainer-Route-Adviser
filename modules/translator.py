from deep_translator import GoogleTranslator

def translate_to_kannada(text):
    try:
        translated = GoogleTranslator(
            source='auto',
            target='kn'
        ).translate(text)
        if translated:
            return translated
    except Exception as e:
        print(f"DeepTranslator error: {e}. Attempting fallback with Gemini...")

    try:
        import google.generativeai as genai
        from config import GEMINI_API_KEY
        if GEMINI_API_KEY:
            genai.configure(api_key=GEMINI_API_KEY, transport='rest')
            for model_name in ["gemini-flash-latest", "gemini-3.8-flash", "gemini-3.5-flash-lite"]:
                try:
                    model = genai.GenerativeModel(model_name)
                    response = model.generate_content(
                        f"Translate this public transport announcement into clear, formal Kannada script only. Do not add any explanation or English notes:\n\n{text}"
                    )
                    if response and response.text:
                        return response.text.strip()
                except Exception:
                    continue
    except Exception as e:
        print(f"Gemini translation fallback error: {e}")

    return "ಗಮನಿಸಿ: ತಾಂತ್ರಿಕ ಕಾರಣಗಳಿಂದಾಗಿ ಕನ್ನಡ ಅನುವಾದ ಲಭ್ಯವಿಲ್ಲ. ದಯವಿಟ್ಟು ಇಂಗ್ಲಿಷ್ ಪ್ರಕಟಣೆಯನ್ನು ಗಮನಿಸಿ."
