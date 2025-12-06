#!/usr/bin/env python3
"""
Test script to verify Gemini API key functionality
"""
import os
import sys
import json
import requests
from dotenv import load_dotenv

def list_available_models(api_key):
    """List available models to find the correct one."""
    print("🔍 Checking available models...")
    
    url = f"https://generativelanguage.googleapis.com/v1beta/models?key={api_key}"
    
    try:
        response = requests.get(url, timeout=30)
        
        if response.status_code == 200:
            data = response.json()
            if 'models' in data:
                print("✅ Available models:")
                for model in data['models']:
                    model_name = model.get('name', 'Unknown')
                    display_name = model.get('displayName', 'Unknown')
                    print(f"  - {model_name} ({display_name})")
                    
                    # Look for models that support generateContent
                    if 'generateContent' in model.get('supportedGenerationMethods', []):
                        print(f"    ✅ Supports generateContent")
                    else:
                        print(f"    ❌ Does not support generateContent")
                return data['models']
        else:
            print(f"❌ Error listing models: {response.status_code}")
            print(response.text)
            return None
            
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return None

def test_gemini_api():
    """Test if the Gemini API key is working correctly."""
    
    print("🔍 Testing Gemini API Key...")
    
    # Load environment variables
    load_dotenv()
    
    api_key = os.getenv('GEMINI_API_KEY')
    if not api_key:
        print("❌ ERROR: GEMINI_API_KEY not found in .env file")
        return False
    
    print(f"✅ API Key found: {api_key[:20]}...")
    
    # First, list available models
    models = list_available_models(api_key)
    if not models:
        return False
    
    # Find a model that supports generateContent
    suitable_model = None
    for model in models:
        if 'generateContent' in model.get('supportedGenerationMethods', []):
            model_name = model.get('name', '')
            if 'gemini' in model_name.lower():
                suitable_model = model_name.split('/')[-1]  # Extract just the model name
                break
    
    if not suitable_model:
        print("❌ No suitable Gemini model found that supports generateContent")
        return False
    
    print(f"🎯 Using model: {suitable_model}")
    
    # Test API endpoint with the found model
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{suitable_model}:generateContent?key={api_key}"
    
    # Simple test payload
    payload = {
        "contents": [{
            "parts": [{
                "text": "Hello! Please respond with 'API is working correctly' if you can read this message."
            }]
        }],
        "generationConfig": {
            "maxOutputTokens": 50,
            "temperature": 0.1,
        }
    }
    
    headers = {
        'Content-Type': 'application/json',
    }
    
    try:
        print("📡 Sending test request to Gemini API...")
        response = requests.post(url, headers=headers, json=payload, timeout=30)
        
        print(f"📊 Response Status: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print("✅ API call successful!")
            
            # Extract and display the response
            if 'candidates' in data and len(data['candidates']) > 0:
                candidate = data['candidates'][0]
                if 'content' in candidate and 'parts' in candidate['content']:
                    parts = candidate['content']['parts']
                    if parts and 'text' in parts[0]:
                        response_text = parts[0]['text']
                        print(f"🤖 Gemini Response: {response_text}")
                        return True
            
            print("📄 Full Response:")
            print(json.dumps(data, indent=2))
            return True
            
        elif response.status_code == 400:
            print("❌ ERROR: Bad Request - Check API key format")
            print("Response:", response.text)
            return False
            
        elif response.status_code == 401:
            print("❌ ERROR: Invalid API Key")
            print("Response:", response.text)
            return False
            
        elif response.status_code == 403:
            print("❌ ERROR: API Key doesn't have permission or quota exceeded")
            print("Response:", response.text)
            return False
            
        else:
            print(f"❌ ERROR: Unexpected status code {response.status_code}")
            print("Response:", response.text)
            return False
            
    except requests.exceptions.Timeout:
        print("❌ ERROR: Request timed out")
        return False
        
    except requests.exceptions.ConnectionError:
        print("❌ ERROR: Could not connect to Gemini API")
        print("Check your internet connection")
        return False
        
    except Exception as e:
        print(f"❌ ERROR: {str(e)}")
        return False

def test_gemini_client_module():
    """Test the existing gemini_client.py module."""
    
    print("\n🔧 Testing existing gemini_client.py module...")
    
    try:
        # Add Frontend directory to path
        sys.path.append(os.path.join(os.getcwd(), 'Frontend'))
        
        from gemini_client import call_gemini, generate_chat_response
        
        # Test basic call
        print("📞 Testing call_gemini function...")
        response = call_gemini("Say 'Test successful' if you receive this.")
        
        if "Test successful" in response or "API is working" in response:
            print("✅ call_gemini function working!")
            print(f"Response: {response[:100]}...")
            return True
        elif "❌" in response or "⚠️" in response:
            print(f"❌ call_gemini failed: {response}")
            return False
        else:
            print(f"🤔 Unexpected response: {response[:200]}...")
            return False
            
    except ImportError as e:
        print(f"❌ ERROR: Could not import gemini_client: {e}")
        return False
        
    except Exception as e:
        print(f"❌ ERROR: {str(e)}")
        return False

if __name__ == "__main__":
    print("=" * 60)
    print("🧪 GEMINI API CONNECTION TEST")
    print("=" * 60)
    
    # Test 1: Direct API call
    api_works = test_gemini_api()
    
    # Test 2: Module integration
    module_works = test_gemini_client_module()
    
    print("\n" + "=" * 60)
    print("📋 TEST RESULTS:")
    print(f"Direct API Test: {'✅ PASS' if api_works else '❌ FAIL'}")
    print(f"Module Test: {'✅ PASS' if module_works else '❌ FAIL'}")
    
    if api_works and module_works:
        print("\n🎉 ALL TESTS PASSED! Gemini API is working correctly.")
        sys.exit(0)
    else:
        print("\n❌ SOME TESTS FAILED! Check the errors above.")
        sys.exit(1)
