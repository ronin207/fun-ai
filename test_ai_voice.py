#!/usr/bin/env python3
"""Test the AI voice upgrade"""

import os
from dotenv import load_dotenv

load_dotenv()

def test_ai_voice():
    try:
        # Import the enhanced voice agent
        from voice_agent import VoiceAgent
        from openai_tts_upgrade import OpenAITTSMixin
        
        class AIVoiceAgent(OpenAITTSMixin, VoiceAgent):
            pass
        
        print("Testing AI voice...")
        agent = AIVoiceAgent()
        agent.speak("Hello! I'm your AI assistant with a natural voice. How do I sound now?")
        print("✅ AI voice test complete!")
        
    except ImportError as e:
        print(f"Install pygame first: pip install pygame")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    test_ai_voice()
