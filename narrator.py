import os
from dotenv import load_dotenv
from elevenlabs.client import ElevenLabs
from elevenlabs import save

load_dotenv()
API_KEY = os.getenv("ELEVEN_API_KEY")

if not API_KEY:
    raise ValueError("API key not found. Make sure your .env file is correct.")


client = ElevenLabs(api_key=API_KEY)

# --- User Input ---
TEXT_TO_SAY = input("Enter the text you want the AI to read: ")
OUTPUT_FILENAME = "output_narration.mp3"

# Rachel's official ElevenLabs voice ID
VOICE_ID = "21m00Tcm4TlvDq8ikWAM"

print("\nGenerating speech with Rachel...\n")

# Generate speech (NEW SDK)
audio = client.text_to_speech.convert(
    voice_id=VOICE_ID,
    model_id="eleven_multilingual_v2",
    text=TEXT_TO_SAY
)

# Save audio to a file
save(audio, OUTPUT_FILENAME)

print(f"Success! Audio saved as: {OUTPUT_FILENAME}")
