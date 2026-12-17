"""
TTS.py
Text-to-Speech (TTS) Demo
Calvin Harmsen
"""

import pyttsx3

# -----------------------------
# SETTINGS
# -----------------------------

TEXT = (
    "Hello, this is a demonstration of a text-to-speech system. "
    "This program converts written text into spoken audio using Python. "
    "The purpose of this test is to evaluate pronunciation, pacing, and naturalness."
)

OUTPUT_FILE = "output_audio.wav"


# -----------------------------
# INITIALIZE ENGINE
# -----------------------------

def initialize_engine():
    """
    Initialize the TTS engine.
    """
    engine = pyttsx3.init()
    return engine


# -----------------------------
# CONFIGURE VOICE
# -----------------------------

def configure_voice(engine):
    """
    Configure voice properties.
    """

    voices = engine.getProperty("voices")

    if voices:
        engine.setProperty("voice", voices[0].id)

    engine.setProperty("rate", 160)
    engine.setProperty("volume", 1.0)


# -----------------------------
# SPEAK TEXT
# -----------------------------

def speak_text(engine, text):
    """
    Play the speech audio.
    """

    engine.say(text)
    engine.runAndWait()


# -----------------------------
# SAVE AUDIO TO FILE
# -----------------------------

def save_to_file(engine, text, filename):
    """
    Save speech to an audio file.
    """

    engine.save_to_file(text, filename)
    engine.runAndWait()


# -----------------------------
# MAIN
# -----------------------------

def main():

    print("Initializing TTS engine...")

    try:
        engine = initialize_engine()

    except Exception as e:
        print("ERROR initializing engine:", e)
        return

    configure_voice(engine)

    print("\nText to synthesize:")
    print(TEXT)

    print("\nPlaying speech...")
    speak_text(engine, TEXT)

    print(f"\nSaving audio to {OUTPUT_FILE}...")
    save_to_file(engine, TEXT, OUTPUT_FILE)

    print("\nDone! Your audio file should be saved.")


if __name__ == "__main__":
    main()