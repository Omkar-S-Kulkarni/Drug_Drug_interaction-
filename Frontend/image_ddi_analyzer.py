import os
import base64
import mimetypes
import json
import requests
from typing import List

from dotenv import load_dotenv
import os

load_dotenv()   # <-- this loads everything from .env


# -----------------------------
# CONFIG
# -----------------------------

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY", "")
OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"

# Strong multimodal model (text + image)
# Ref: https://openrouter.ai/google/gemini-3-pro-preview
MODEL_ID = "google/gemini-2.5-flash"


# -----------------------------
# HELPER: encode image file -> data URL (base64)
# -----------------------------

def encode_image_to_data_url(image_path: str) -> str:
    """
    Read a local image file and return a data URL that can be sent to OpenRouter.

    Example return value:
    "data:image/jpeg;base64,AAAA..."
    """
    if not os.path.exists(image_path):
        raise FileNotFoundError(f"Image not found: {image_path}")

    mime_type, _ = mimetypes.guess_type(image_path)
    if mime_type is None:
        # Default to jpeg if unknown
        mime_type = "image/jpeg"

    with open(image_path, "rb") as f:
        b64 = base64.b64encode(f.read()).decode("utf-8")

    return f"data:{mime_type};base64,{b64}"


# -----------------------------
# CORE: call OpenRouter with text + one or more images
# -----------------------------

def _call_openrouter_vision(user_prompt: str, image_paths: List[str]) -> str:
    """
    Send a text prompt + one or more images to OpenRouter vision model and
    return the assistant's reply as a string.
    """

    if not OPENROUTER_API_KEY:
        raise RuntimeError(
            "OPENROUTER_API_KEY is not set. "
            "Export it in your terminal: export OPENROUTER_API_KEY='sk-or-...'"
        )

    # Build multimodal content: text + multiple images
    content = [
        {
            "type": "text",
            "text": user_prompt,
        }
    ]

    for path in image_paths:
        data_url = encode_image_to_data_url(path)
        content.append(
            {
                "type": "image_url",
                "image_url": {
                    "url": data_url,
                },
            }
        )

    messages = [
        {
            "role": "user",
            "content": content,
        }
    ]

    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
        # Optional but recommended
        "HTTP-Referer": "http://localhost",  # change to your app URL in production
        "X-Title": "DDI Image Analyzer",
    }

    payload = {
        "model": MODEL_ID,
        "messages": messages,
        "stream": False,
        "max_tokens": 1024   
        # Optional: you can tweak temperature etc. if you want
        # "temperature": 0.3,
    }

    response = requests.post(
        OPENROUTER_URL,
        headers=headers,
        data=json.dumps(payload),
        timeout=120,
    )

    if response.status_code != 200:
        raise RuntimeError(
            f"OpenRouter API error {response.status_code}: {response.text}"
        )

    data = response.json()

    # For OpenAI-compatible chat/completions, content is usually a string
    try:
        return data["choices"][0]["message"]["content"]
    except Exception:
        # Fallback debug print
        raise RuntimeError(f"Unexpected OpenRouter response format: {json.dumps(data, indent=2)}")


# -----------------------------
# PUBLIC: analyze ONE prescription image
# -----------------------------

def analyze_prescription_image(prescription_path: str) -> str:
    """
    1 image: doctor prescription.

    Task:
    - Extract drug names from the prescription.
    - Give exactly 5 lines of explanation about the safety of taking all of them together.
    - Always include a medical disclaimer at the end.
    """

    prompt = (
        "You are a cautious clinical pharmacist assistant.\n"
        "The user has uploaded ONE prescription image. Your job:\n"
        "1) Carefully read the prescription and extract all drug names (brand and generic) and, if visible, dosage.\n"
        "2) First, output a short bullet list of the drugs.\n"
        "3) Then, in EXACTLY 5 lines, explain the overall safety of taking these drugs together at the same time.\n"
        "   - Mention any important interactions or organ toxicity risks (e.g., liver, kidney, heart).\n"
        "   - If you are uncertain about anything, explicitly say you are not sure.\n"
        "4) If the image is not a prescription or text is unreadable, clearly say that you cannot read it.\n"
        "5) ALWAYS end with the sentence: 'This is not medical advice. Please consult your doctor or pharmacist before making any decision.'\n"
    )

    return _call_openrouter_vision(prompt, [prescription_path])


# -----------------------------
# PUBLIC: analyze MULTIPLE drug/syrup images
# -----------------------------

def analyze_drug_images(image_paths: List[str]) -> str:
    """
    2+ images: drug strips, tablets, syrups, etc.

    Task:
    - Extract ALL drug names from all images.
    - Give exactly 5 lines of explanation about the safety of taking these drugs together.
    - Enforce at least 2 images.
    """

    if len(image_paths) < 2:
        raise ValueError("For drug/syrup analysis you must provide at least 2 images.")

    prompt = (
        "You are a cautious clinical pharmacist assistant.\n"
        "The user has uploaded several images of drug packs/tablets/syrups.\n"
        "Your job:\n"
        "1) From ALL the images, extract the drug names (brand and generic) and, if visible, strengths.\n"
        "2) First, output a bullet list of ALL unique drugs you detect.\n"
        "3) Then, in EXACTLY 5 lines, explain the overall safety of taking these drugs at the same time.\n"
        "   - Mention any serious contraindications, major interactions, and organ-specific risks.\n"
        "   - If you cannot read some labels, clearly mention that.\n"
        "4) ALWAYS end with the sentence: 'This is not medical advice. Please consult your doctor or pharmacist before making any decision.'\n"
    )

    return _call_openrouter_vision(prompt, image_paths)


# -----------------------------
# SIMPLE TERMINAL INTERFACE (for testing now)
# -----------------------------

def _run_cli():
    """
    Simple terminal-based menu so you can test everything WITHOUT Dash.

    Later, in Dash, you will just call:
        analyze_prescription_image(path)
        analyze_drug_images(list_of_paths)
    """

    print("=== DDI Image Analyzer (OpenRouter) ===")
    print("1. Analyze ONE prescription image")
    print("2. Analyze MULTIPLE drug/syrup images")
    print("0. Exit")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        path = input("Enter path to prescription image: ").strip()
        try:
            print("\n--- Sending to model (prescription) ---\n")
            answer = analyze_prescription_image(path)
            print("\n=== MODEL RESPONSE ===\n")
            print(answer)
        except Exception as e:
            print(f"\n[ERROR] {e}")

    elif choice == "2":
        num_str = input("How many images do you want to analyze? (at least 2): ").strip()
        try:
            n = int(num_str)
        except ValueError:
            print("Invalid number.")
            return

        if n < 2:
            print("You must provide at least 2 images for this option.")
            return

        paths = []
        for i in range(n):
            p = input(f"Enter path for image #{i+1}: ").strip()
            paths.append(p)

        try:
            print("\n--- Sending to model (drug images) ---\n")
            answer = analyze_drug_images(paths)
            print("\n=== MODEL RESPONSE ===\n")
            print(answer)
        except Exception as e:
            print(f"\n[ERROR] {e}")

    elif choice == "0":
        print("Bye!")
    else:
        print("Invalid choice.")


if __name__ == "__main__":
    _run_cli()
