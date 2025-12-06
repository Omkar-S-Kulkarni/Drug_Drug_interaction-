# D:\10_projects\DDI\Frontend\config.py
import os
from dotenv import load_dotenv

# Load environment variables
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
env_path = os.path.join(BASE_DIR, '.env')
load_dotenv(env_path)

# Configuration
OPENROUTER_API_KEY = os.getenv('OPENROUTER_API_KEY', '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')
DEBUG = True

print(f"✅ Config loaded. OpenRouter API Key: {OPENROUTER_API_KEY[:20]}...")
