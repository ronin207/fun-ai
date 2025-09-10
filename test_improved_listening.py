#!/usr/bin/env python3
"""
Test the Improved Listening System
Demonstrates the better pause detection that solves the cut-off problem
"""

import os
from dotenv import load_dotenv

load_dotenv()

def test_basic_listening():
    """Test the improved listening functionality in isolation"""
    print("🧪 Testing Improved Speech Recognition")
    print("=" * 50)
    print("This will test the new listening system that waits for natural pauses")
    print("instead of cutting you off mid-sentence!")
    print("=" * 50)
    
    try:
        from improved_listening import ImprovedSpeechRecognizer
        
        recognizer = ImprovedSpeechRecognizer()
        
        print("\n🎤 Testing patient listening mode...")
        print("Try saying something like:")
        print('"Hello... um... I was thinking about... what I wanted to ask you"')
        print("Notice how it waits for your natural pauses!\n")
        
        result = recognizer.listen_with_pause_detection(
            initial_timeout=10,
            max_phrase_time=30,
            pause_threshold=1.5
        )
        
        if result:
            print(f"🎯 Successfully captured: '{result}'")
            print("✅ The system waited for your complete thought!")
        else:
            print("🤔 No speech was detected")
            
    except ImportError as e:
        print(f"❌ Could not import improved listening: {e}")
    except Exception as e:
        print(f"❌ Error testing listening: {e}")

def test_with_voice_agent():
    """Test the improved listening integrated with the voice agent"""
    print("\n🤖 Testing with Enhanced Voice Agent")
    print("=" * 40)
    
    if not os.getenv("OPENAI_API_KEY"):
        print("❌ OPENAI_API_KEY not found - text-only mode")
        print("Set your API key to test with full voice features")
        return
    
    try:
        from proactive_agent import EnhancedVoiceAgent
        
        print("🔧 Creating enhanced voice agent with improved listening...")
        agent = EnhancedVoiceAgent(user_id="test_user")
        
        if agent.initialized:
            print("✅ Enhanced agent ready!")
            print("\n🎤 The agent now uses:")
            print("   • Patient listening mode (waits for natural pauses)")
            print("   • Natural AI voice")
            print("   • Proactive conversations")
            print("   • Memory across sessions")
            print("\n💡 Try saying 'set listening relaxed' for even more patient listening")
            print("💡 Or 'set listening quick' to test the old behavior")
            print("\nStarting conversation...")
            
            agent.start_conversation()
        else:
            print("❌ Failed to initialize enhanced agent")
            
    except Exception as e:
        print(f"❌ Error testing with voice agent: {e}")

def main():
    """Main test menu"""
    print("🎤 Improved Listening System Test")
    print("=" * 40)
    print("Choose what to test:")
    print("1. Basic improved listening (no AI required)")
    print("2. Full voice agent with improved listening")
    print("3. Both")
    print("4. Exit")
    
    while True:
        choice = input("\nEnter choice (1-4): ").strip()
        
        if choice == "1":
            test_basic_listening()
            break
        elif choice == "2":
            test_with_voice_agent()
            break
        elif choice == "3":
            test_basic_listening()
            print("\n" + "="*50 + "\n")
            test_with_voice_agent()
            break
        elif choice == "4":
            print("👋 Testing complete!")
            break
        else:
            print("❌ Invalid choice. Please enter 1-4.")

if __name__ == "__main__":
    main()

