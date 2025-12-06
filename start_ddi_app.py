#!/usr/bin/env python3
"""
DDI Chatbot Application Startup Script (Render Compatible)
"""

import os
import sys

def main():
    print("🚀 Starting DDI Chatbot Dashboard (Render Deployment)")
    print("=" * 50)

    # Add Frontend to Python path
    frontend_path = os.path.join(os.getcwd(), "Frontend")
    if frontend_path not in sys.path:
        sys.path.insert(0, frontend_path)

    print(f"📁 Frontend path loaded: {frontend_path}")

    try:
        from app import app  # Import Dash app
        print("✅ App imported successfully")

        # Get port assigned by Render
        port = int(os.environ.get("PORT", 8050))

        print(f"🌐 Running on port: {port}")
        print("=" * 50)

        # Start the app
        app.run_server(
            host="0.0.0.0",   # Required for Render
            port=port,
            debug=False       # Must be off in production
        )

    except Exception as e:
        print(f"❌ Error starting app: {e}")
        return 1

if __name__ == "__main__":
    sys.exit(main())
