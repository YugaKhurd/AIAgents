"""
Quick test script to verify Ollama integration is working.
Run this to confirm the setup before running the full system.
"""

import sys
from agents.ollama_wrapper import OllamaChatWrapper


def test_ollama_connection():
    """Test basic Ollama connection and model availability."""
    print("Testing Ollama connection...")
    
    try:
        wrapper = OllamaChatWrapper()
        print(f"✓ Successfully initialized Ollama wrapper")
        print(f"  - Base URL: {wrapper.base_url}")
        print(f"  - Model: {wrapper.model}")
        
        # Test a simple invoke
        print(f"\nTesting model invocation...")
        response = wrapper.invoke("Say 'Hello, Ollama is working!' and nothing else.")
        
        print(f"✓ Model response received:")
        print(f"  {response.content[:100]}...")
        
        print("\n✓ Ollama integration is working correctly!")
        return True
        
    except Exception as e:
        print(f"✗ Error: {str(e)}")
        print(f"\nDEBUGGING STEPS:")
        print(f"1. Make sure Ollama is running: ollama serve")
        print(f"2. Make sure the model is pulled: ollama pull mistral")
        print(f"3. Check .env file OLLAMA_BASE_URL and OLLAMA_MODEL settings")
        print(f"4. Check that ollama and python-dotenv are installed: pip install ollama python-dotenv")
        return False


if __name__ == "__main__":
    success = test_ollama_connection()
    sys.exit(0 if success else 1)
