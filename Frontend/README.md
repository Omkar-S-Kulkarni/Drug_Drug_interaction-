DDI Frontend — Gemini integration

What I added
- `gemini_client.py`: lightweight wrapper to call the Gemini / Generative API. Uses `.env` for `GEMINI_API_KEY` and optional `GEMINI_API_URL`.
- Updated `chatbot.py` to call `gemini_client.generate_chat_response` for real answers (with medical-history and conversation context when available).
- Updated `drug_interaction.py` to call `gemini_client.analyze_drug_interaction` and added an image upload (max 3) with a Gemini-based OCR fallback.
- `requirements.txt`: minimal Python dependencies.

Setup
1. Put your Gemini API key in the workspace `.env` (top-level `d:\10_projects\DDI\.env`) as:

   GEMINI_API_KEY=YOUR_KEY_HERE

   Optionally set `GEMINI_API_URL` if you need a custom endpoint.

2. Install requirements:

   pip install -r requirements.txt

Run
1. From the `Frontend` folder run the Dash app:

   python app.py

Notes & caveats
- The `gemini_client` implementation uses a generic HTTP payload. Depending on the exact Gemini / Generative API endpoint you use, you may need to adapt the request body schema (some endpoints expect `messages`/`input`/`prompt` shapes).
- OCR via Gemini is a fallback: for reliable OCR, integrate Tesseract (`pytesseract`) or a vision API and replace `extract_text_from_base64_images`.
- The code includes safe fallbacks that return informative messages if the Gemini API key is not configured or a call fails.

Next steps I can take for you
- Implement a robust RAG pipeline (embeddings + FAISS) using Gemini embeddings and local vector store.
- Add Tesseract-based OCR and a test suite.
- Harden the JSON parsing and return strict JSON from the Gemini prompts for predictable UI rendering.
