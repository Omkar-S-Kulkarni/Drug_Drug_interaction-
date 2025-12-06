#!/usr/bin/env python3
"""
DDI Chatbot Application Startup Script
Run this script to start the DDI Chatbot Dashboard
"""
import os
import sys

def main():
    print("🚀 DDI Chatbot Dashboard Startup")
    print("=" * 50)
    
    # Add Frontend to Python path
    frontend_path = os.path.join(os.getcwd(), 'Frontend')
    if frontend_path not in sys.path:
        sys.path.insert(0, frontend_path)
    
    print(f"📁 Frontend path: {frontend_path}")
    
    try:
        # Import and run the app
        from app import app
        
        print("✅ Application imported successfully")
        print("📱 Starting DDI Chatbot Dashboard...")
        print("🌐 Open your browser and navigate to: http://127.0.0.1:8050")
        print("🛑 Press Ctrl+C to stop the server")
        print("=" * 50)
        
        # Run the app
        app.run(debug=True, port=8050, host='0.0.0.0')
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        print("💡 Make sure you're in the correct directory and all dependencies are installed")
        return 1
    except Exception as e:
        print(f"❌ Startup error: {e}")
        return 1

if __name__ == "__main__":
    sys.exit(main())
