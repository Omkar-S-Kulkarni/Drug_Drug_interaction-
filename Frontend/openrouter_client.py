import os
import requests
from dotenv import load_dotenv

# Load environment variables (.env file)
load_dotenv()

# OpenRouter API Configuration
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY", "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")
MODEL_NAME = "google/gemini-2.0-flash-001"  # Using Gemini model through OpenRouter
OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"

if not OPENROUTER_API_KEY:
    raise ValueError("❌ ERROR: OPENROUTER_API_KEY is missing from your .env file!")

# ---------------------------------------------------------------------
# 1. Helper: Make API request to OpenRouter
# ---------------------------------------------------------------------
def make_openrouter_request(messages, temperature=0.7):
    """
    Make a request to OpenRouter API
    messages: list of dicts with 'role' and 'content'
    """
    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
        "HTTP-Referer": "http://localhost:8050",  # Optional: your app URL
        "X-Title": "DDI Chatbot"  # Optional: your app name
    }
    
    payload = {
        "model": MODEL_NAME,
        "messages": messages,
        "temperature": temperature,
        "max_tokens": 2048
    }

    try:
        response = requests.post(OPENROUTER_URL, json=payload, headers=headers)
        response.raise_for_status()
        data = response.json()
        return data["choices"][0]["message"]["content"].strip()
    except requests.exceptions.RequestException as e:
        return f"❌ OpenRouter API Error: {str(e)}"
    except KeyError as e:
        return f"❌ OpenRouter Response Error: Missing key {str(e)}"
    except Exception as e:
        return f"❌ OpenRouter Error: {str(e)}"


# ---------------------------------------------------------------------
# 2. General text generation
# ---------------------------------------------------------------------
def generate_text(prompt: str) -> str:
    messages = [{"role": "user", "content": prompt}]
    return make_openrouter_request(messages)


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

    messages = [{"role": "user", "content": prompt}]
    return make_openrouter_request(messages)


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

    messages = [{"role": "user", "content": prompt}]
    return make_openrouter_request(messages)


# ---------------------------------------------------------------------
# 5. Chat history-compatible response generator
# ---------------------------------------------------------------------
def generate_chat_response(message: str, history: list = None, medical_history: str = None) -> str:
    """
    Generate chat response with conversation history and optional medical context
    
    Args:
        message: Current user message
        history: List of previous chat entries with 'question' and 'answer'
        medical_history: Optional patient medical history string
    """
    messages = []
    
    # System prompt
    system_prompt = """You are a helpful DDI (Drug-Drug Interaction) chatbot assistant. You provide medical information about drug interactions, food-drug interactions, and general health guidance. Always be clear, accurate, and helpful. If you're unsure about something, recommend consulting a healthcare professional."""
    
    if medical_history:
        system_prompt += f"\n\nPatient Medical Context:\n{medical_history}"
    
    messages.append({"role": "system", "content": system_prompt})
    
    # Add conversation history
    if history:
        for entry in history[-5:]:  # Last 5 entries to avoid context overflow
            messages.append({"role": "user", "content": entry['question']})
            messages.append({"role": "assistant", "content": entry['answer']})
    
    # Add current message
    messages.append({"role": "user", "content": message})
    
    return make_openrouter_request(messages)


# ---------------------------------------------------------------------
# 6. Chat with history (alternative interface)
# ---------------------------------------------------------------------
def chat_with_history(history: list, message: str) -> str:
    """
    Alternative interface that uses OpenRouter format history
    history = list of dicts: {"role": "user"/"assistant", "content": "message"}
    """
    messages = [
        {"role": "system", "content": "You are a helpful DDI chatbot assistant."}
    ]
    messages.extend(history)
    messages.append({"role": "user", "content": message})
    
    return make_openrouter_request(messages)


# ---------------------------------------------------------------------
# 7. Image analysis (Note: OpenRouter doesn't support image analysis like Gemini Vision)
# ---------------------------------------------------------------------
def analyze_image_with_text(image_bytes: bytes, question: str) -> str:
    """
    Note: OpenRouter doesn't support image analysis like Gemini Vision.
    This function returns a message indicating the limitation.
    """
    return "❌ Image analysis is not supported with OpenRouter. Please use text-only queries for drug and food interaction analysis."
