#!/usr/bin/env python3
"""
Test script to verify OpenRouter API integration
"""

import sys
import os

# Add Frontend directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'Frontend'))

def test_openrouter_client():
    """Test the OpenRouter client functionality"""
    print("🧪 Testing OpenRouter API Integration...")
    
    try:
        from openrouter_client import generate_text, analyze_drug_interaction, analyze_food_interaction, generate_chat_response
        print("✅ Successfully imported OpenRouter client functions")
    except ImportError as e:
        print(f"❌ Failed to import OpenRouter client: {e}")
        return False
    
    # Test 1: Basic text generation
    print("\n📝 Test 1: Basic text generation...")
    try:
        response = generate_text("Hello, can you help me with medical information?")
        print(f"✅ Basic text generation works: {response[:100]}...")
    except Exception as e:
        print(f"❌ Basic text generation failed: {e}")
        return False
    
    # Test 2: Drug interaction analysis
    print("\n💊 Test 2: Drug interaction analysis...")
    try:
        response = analyze_drug_interaction("Aspirin", "Ibuprofen")
        print(f"✅ Drug interaction analysis works: {response[:100]}...")
    except Exception as e:
        print(f"❌ Drug interaction analysis failed: {e}")
        return False
    
    # Test 3: Food-drug interaction analysis
    print("\n🍎 Test 3: Food-drug interaction analysis...")
    try:
        response = analyze_food_interaction("Grapefruit", "Atorvastatin")
        print(f"✅ Food-drug interaction analysis works: {response[:100]}...")
    except Exception as e:
        print(f"❌ Food-drug interaction analysis failed: {e}")
        return False
    
    # Test 4: Chat with history
    print("\n💬 Test 4: Chat with history...")
    try:
        history = [
            {"question": "What is Aspirin?", "answer": "Aspirin is a medication used to reduce pain, fever, or inflammation."}
        ]
        response = generate_chat_response(
            "What are the side effects of Aspirin?", 
            history=history,
            medical_history="Patient: John Doe, Age: 45, Allergies: None"
        )
        print(f"✅ Chat with history works: {response[:100]}...")
    except Exception as e:
        print(f"❌ Chat with history failed: {e}")
        return False
    
    print("\n🎉 All tests passed! OpenRouter integration is working correctly.")
    return True

def test_config():
    """Test configuration loading"""
    print("\n⚙️ Testing configuration...")
    
    try:
        from Frontend.config import OPENROUTER_API_KEY
        if OPENROUTER_API_KEY:
            print(f"✅ OpenRouter API key loaded: {OPENROUTER_API_KEY[:20]}...")
            return True
        else:
            print("❌ OpenRouter API key is empty")
            return False
    except Exception as e:
        print(f"❌ Configuration test failed: {e}")
        return False

if __name__ == "__main__":
    print("🚀 Starting OpenRouter API Tests\n")
    
    # Test configuration first
    config_ok = test_config()
    
    if config_ok:
        # Test OpenRouter client
        client_ok = test_openrouter_client()
        
        if client_ok:
            print("\n✅ All tests completed successfully!")
            print("🎯 The DDI Chatbot is ready to use with OpenRouter!")
        else:
            print("\n❌ Some tests failed. Please check the errors above.")
            sys.exit(1)
    else:
        print("\n❌ Configuration test failed. Please check your .env file.")
        sys.exit(1)
