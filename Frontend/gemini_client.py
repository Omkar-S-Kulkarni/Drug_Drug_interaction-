import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables (.env file)
load_dotenv()

# Fetch API key safely
API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    raise ValueError("❌ ERROR: GEMINI_API_KEY is missing from your .env file!")

# Configure Gemini client
genai.configure(api_key=API_KEY)


# ---------------------------------------------------------------------
# 1. Helper: Create model instance
# ---------------------------------------------------------------------
def get_model():
    """
    Returns a properly initialized Gemini model.
    Change model name here if needed.
    """
    return genai.GenerativeModel("gemini-pro")


# ---------------------------------------------------------------------
# 2. General text generation
# ---------------------------------------------------------------------
def generate_text(prompt: str) -> str:
    try:
        model = get_model()
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"❌ Gemini Error: {str(e)}"


# ---------------------------------------------------------------------
# 3. Drug-Drug interaction handler
# ---------------------------------------------------------------------
def analyze_drug_interaction(drug1: str, drug2: str) -> str:
    prompt = f"""
    You are a medical drug interaction assistant.

    Analyze the interaction between the two drugs:

    Drug 1: {drug1}
    Drug 2: {drug2}

    Provide:
    - Interaction severity (High/Medium/Low)
    - Symptoms & risks
    - Mechanism (if known)
    - Recommendations (Do/Don't)
    """

    return generate_text(prompt)


# ---------------------------------------------------------------------
# 4. Food–Drug interaction handler
# ---------------------------------------------------------------------
def analyze_food_interaction(food: str, drug: str) -> str:
    prompt = f"""
    You are a medical advisory AI.

    Analyze the food–drug interaction.

    Food: {food}
    Drug: {drug}

    Provide:
    - Risk level (High/Medium/Low)
    - Side effects
    - What happens in the body
    - What to avoid / what to take with meals
    - Safer alternatives
    """

    return generate_text(prompt)


# ---------------------------------------------------------------------
# 5. Image + text multimodal analysis (Gemini Vision)
# ---------------------------------------------------------------------
def analyze_image_with_text(image_bytes: bytes, question: str) -> str:
    try:
        model = genai.GenerativeModel("gemini-pro-vision")
        response = model.generate_content(
            [
                {"mime_type": "image/jpeg", "data": image_bytes},
                question
            ]
        )
        return response.text
    except Exception as e:
        return f"❌ Multimodal Error: {str(e)}"


# ---------------------------------------------------------------------
# 6. Chat history-compatible response generator
# ---------------------------------------------------------------------
def chat_with_history(history: list, message: str) -> str:
    """
    history = list of dicts:
      { "role": "user"/"model", "text": "message_content" }
    """
    try:
        model = get_model()
        chat = model.start_chat(history=history)
        response = chat.send_message(message)
        return response.text
    except Exception as e:
        return f"❌ Chat Error: {str(e)}"
