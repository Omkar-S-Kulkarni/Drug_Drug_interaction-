#!/usr/bin/env python3
"""
Test script to verify DDI Chatbot application components
"""
import os
import sys

def test_imports():
    """Test all required imports"""
    print("🔍 Testing imports...")
    
    try:
        import dash
        print("✅ Dash imported successfully")
    except Exception as e:
        print(f"❌ Dash import failed: {e}")
        return False
    
    try:
        import dash_bootstrap_components as dbc
        print("✅ Dash Bootstrap Components imported successfully")
    except Exception as e:
        print(f"❌ Dash Bootstrap Components import failed: {e}")
        return False
    
    try:
        import requests
        print("✅ Requests imported successfully")
    except Exception as e:
        print(f"❌ Requests import failed: {e}")
        return False
    
    try:
        from dotenv import load_dotenv
        print("✅ Python-dotenv imported successfully")
    except Exception as e:
        print(f"❌ Python-dotenv import failed: {e}")
        return False
    
    return True

def test_openrouter():
    """Test OpenRouter API connection"""
    print("\n🔍 Testing OpenRouter API...")
    
    try:
        # Add Frontend to path
        frontend_path = os.path.join(os.getcwd(), 'Frontend')
        if frontend_path not in sys.path:
            sys.path.append(frontend_path)
        
        from openrouter_client import generate_chat_response
        print("✅ OpenRouter client imported successfully")
        
        # Test API call
        response = generate_chat_response("Hello, this is a test message.")
        if response and len(response) > 10:
            print("✅ OpenRouter API test successful")
            print(f"   Response preview: {response[:100]}...")
            return True
        else:
            print("❌ OpenRouter API returned empty or invalid response")
            return False
            
    except Exception as e:
        print(f"❌ OpenRouter API test failed: {e}")
        return False

def test_data_store():
    """Test data store functionality"""
    print("\n🔍 Testing data store...")
    
    try:
        # Add Frontend to path
        frontend_path = os.path.join(os.getcwd(), 'Frontend')
        if frontend_path not in sys.path:
            sys.path.append(frontend_path)
        
        from data_store import load_patient_data, find_patient_by_name
        print("✅ Data store imported successfully")
        
        # Test patient data loading
        patients = load_patient_data()
        if patients:
            print(f"✅ Patient data loaded successfully ({len(patients)} patients)")
            
            # Test patient search
            if len(patients) > 0:
                first_patient = patients[0]
                if 'Name' in first_patient:
                    name = first_patient['Name']
                    found = find_patient_by_name(name)
                    if found:
                        print(f"✅ Patient search successful (found: {name})")
                        return True
                    else:
                        print("❌ Patient search failed")
                        return False
        else:
            print("⚠️ No patient data found (files may be missing)")
            return True  # Not a failure, just missing data files
            
    except Exception as e:
        print(f"❌ Data store test failed: {e}")
        return False

def test_app_components():
    """Test app component imports"""
    print("\n🔍 Testing app components...")
    
    try:
        # Add Frontend to path
        frontend_path = os.path.join(os.getcwd(), 'Frontend')
        if frontend_path not in sys.path:
            sys.path.append(frontend_path)
        
        # Test all component imports
        from chatbot import chatbot_layout, register_callbacks
        print("✅ Chatbot component imported successfully")
        
        from drug_interaction import drug_interaction_layout, register_drug_callbacks
        print("✅ Drug interaction component imported successfully")
        
        from food_interaction import food_interaction_layout, register_food_callbacks
        print("✅ Food interaction component imported successfully")
        
        from history_questions import history_questions_layout, register_history_callbacks
        print("✅ History questions component imported successfully")
        
        from about_model import about_model_layout, register_about_callbacks
        print("✅ About model component imported successfully")
        
        from medical_guide import medical_guide_layout, register_guide_callbacks
        print("✅ Medical guide component imported successfully")
        
        return True
        
    except Exception as e:
        print(f"❌ App component test failed: {e}")
        return False

def main():
    """Run all tests"""
    print("🚀 DDI Chatbot Application Test Suite")
    print("=" * 50)
    
    tests = [
        ("Imports", test_imports),
        ("OpenRouter API", test_openrouter),
        ("Data Store", test_data_store),
        ("App Components", test_app_components),
    ]
    
    results = []
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"❌ {test_name} test crashed: {e}")
            results.append((test_name, False))
    
    print("\n" + "=" * 50)
    print("📊 TEST SUMMARY")
    print("=" * 50)
    
    passed = 0
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status}: {test_name}")
        if result:
            passed += 1
    
    print(f"\nResults: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! The application should work correctly.")
        return 0
    else:
        print("⚠️ Some tests failed. Please check the errors above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
