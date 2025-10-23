#!/usr/bin/env python3
"""
Startup script for the Mathematical Calculator Web Application
"""

import subprocess
import sys
import os

def install_requirements():
    """Install required packages"""
    print("Installing required packages...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✓ Requirements installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Error installing requirements: {e}")
        return False

def run_flask_app():
    """Run the Flask application"""
    print("Starting Mathematical Calculator Web Application...")
    print("The application will be available at: http://localhost:5000")
    print("Press Ctrl+C to stop the server")
    print("-" * 50)
    
    try:
        # Import and run the Flask app
        from app import app
        app.run(debug=True, host='0.0.0.0', port=5000)
    except KeyboardInterrupt:
        print("\n✓ Calculator application stopped.")
    except Exception as e:
        print(f"✗ Error running application: {e}")

def main():
    """Main function"""
    print("=" * 60)
    print("           MATHEMATICAL CALCULATOR WEB APP")
    print("=" * 60)
    
    # Check if requirements.txt exists
    if not os.path.exists("requirements.txt"):
        print("✗ requirements.txt not found!")
        return
    
    # Install requirements
    if not install_requirements():
        return
    
    # Run the Flask app
    run_flask_app()

if __name__ == "__main__":
    main()
