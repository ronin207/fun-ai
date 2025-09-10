#!/usr/bin/env python3
"""
Enhanced Voice Agent Demo
Natural AI voice + Proactive conversations + Memory
"""

import os
from dotenv import load_dotenv
from proactive_agent import EnhancedVoiceAgent

# Load environment variables
load_dotenv()

def main():
    print("🎤 Enhanced Voice Agent Demo")
    print("=" * 50)
    print("This demo uses the natural AI voice you liked from test_ai_voice.py")
    print("Plus proactive conversations and memory features!")
    print("=" * 50)
    
    # Check requirements
    if not os.getenv("OPENAI_API_KEY"):
        print("❌ Error: OPENAI_API_KEY not found")
        print("Please set your OpenAI API key in .env file")
        return
    
    try:
        # Create enhanced voice agent
        print("\n🔧 Initializing Enhanced Voice Agent...")
        agent = EnhancedVoiceAgent(user_id="demo_user")
        
        if agent.initialized:
            print(f"✅ {agent.get_status()}")
            print("\n🎤 Starting conversation with natural AI voice...")
            print("Features enabled:")
            print("  • Natural AI voice (OpenAI TTS)")
            print("  • Long-term memory")
            print("  • Proactive conversations")
            print("  • User profiling")
            print("\nSay 'exit' or 'quit' to end the conversation")
            print("Say 'set proactivity off/low/normal/high' to adjust proactivity")
            print("=" * 50)
            
            # Start the conversation
            agent.start_conversation()
        else:
            print("❌ Failed to initialize. Check the error messages above.")
            print("\nAlternative: You can run test_ai_voice.py for basic voice testing")
            
    except KeyboardInterrupt:
        print("\n\n👋 Demo ended by user")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")

if __name__ == "__main__":
    main()
