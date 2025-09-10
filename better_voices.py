#!/usr/bin/env python3
"""
Find better voices and offer OpenAI TTS upgrade
"""

import pyttsx3
import os

def test_best_voices():
    """Test the most natural voices"""
    print("🎤 TESTING BEST NATURAL VOICES")
    print("=" * 40)
    
    # Best voices from the diagnostic (most natural-sounding)
    best_voices = [
        (138, "Samantha"),    # Usually the most natural female
        (17, "Daniel"),       # Natural British male
        (86, "Karen"),        # Australian female
        (49, "Fred"),         # Classic male
        (100, "Moira"),       # Irish female
    ]
    
    test_text = "Hello! I'm your voice assistant. How does this voice sound?"
    
    try:
        engine = pyttsx3.init()
        voices = engine.getProperty('voices')
        
        for voice_id, name in best_voices:
            if voice_id < len(voices):
                print(f"\n🎤 Testing {voice_id}: {name}")
                
                engine.setProperty('voice', voices[voice_id].id)
                engine.setProperty('rate', 180)
                engine.setProperty('volume', 0.9)
                
                engine.say(test_text)
                engine.runAndWait()
                
                response = input("Rate this voice (1-5, 5=best): ").strip()
                if response == "5":
                    print(f"✅ Excellent! Using {name} (voice {voice_id})")
                    return voice_id
                elif response in ["3", "4"]:
                    print(f"👍 {name} is decent")
                
        print("\n😔 System voices still sound robotic...")
        return None
        
    except Exception as e:
        print(f"Error: {e}")
        return None

def create_openai_tts_upgrade():
    """Create OpenAI TTS upgrade"""
    print("\n🚀 CREATING OPENAI TTS UPGRADE")
    print("=" * 40)
    print("This will give you MUCH more natural voices!")
    
    # Create the upgrade file
    upgrade_code = '''#!/usr/bin/env python3
"""
OpenAI TTS Upgrade - Natural AI Voices
"""

import io
import pygame
from openai import OpenAI

class OpenAITTSMixin:
    """Add natural AI voices to your voice agent"""
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        try:
            pygame.mixer.init(frequency=24000, size=-16, channels=2, buffer=512)
            self.ai_tts_ready = True
            print("🎤 Natural AI voices activated!")
        except Exception as e:
            print(f"AI TTS setup failed: {e}")
            self.ai_tts_ready = False
    
    def speak(self, text: str):
        """Speak with natural AI voice"""
        if not self.ai_tts_ready:
            return super().speak(text)
        
        try:
            print("🎤 AI speaking...")
            
            # Generate natural speech
            response = self.client.audio.speech.create(
                model="tts-1",
                voice="alloy",  # Very natural voice
                input=text,
                speed=1.0
            )
            
            # Play the audio
            audio_data = io.BytesIO(response.content)
            pygame.mixer.music.load(audio_data)
            pygame.mixer.music.play()
            
            # Wait for completion
            while pygame.mixer.music.get_busy():
                pygame.time.wait(50)
                
        except Exception as e:
            print(f"AI TTS error: {e}")
            super().speak(text)  # Fallback to system voice

# To use this, install pygame first:
# pip install pygame
'''
    
    with open("openai_tts_upgrade.py", "w") as f:
        f.write(upgrade_code)
    
    # Create simple test
    test_code = '''#!/usr/bin/env python3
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
'''
    
    with open("test_ai_voice.py", "w") as f:
        f.write(test_code)
    
    print("✅ Created upgrade files!")
    print("\n📁 Files:")
    print("   📄 openai_tts_upgrade.py")
    print("   📄 test_ai_voice.py")
    
    print(f"\n🚀 To use natural AI voices:")
    print("1. pip install pygame")
    print("2. python test_ai_voice.py")
    print("3. If it sounds good, use AIVoiceAgent in your demos!")

def main():
    print("🎤 VOICE QUALITY SOLUTIONS")
    print("=" * 30)
    print("Let's find you a better voice!\n")
    
    # Test system voices first
    best_system_voice = test_best_voices()
    
    if best_system_voice:
        print(f"\n✅ Found decent system voice: {best_system_voice}")
        # Update .env
        env_content = f"TTS_VOICE_ID={best_system_voice}\n"
        try:
            # Append to .env
            with open(".env", "a") as f:
                f.write(env_content)
            print("Updated .env file")
        except:
            print(f"Add to .env: TTS_VOICE_ID={best_system_voice}")
    
    print(f"\n💡 For MUCH better quality:")
    upgrade = input("Create OpenAI TTS upgrade? (y/n): ").strip().lower()
    
    if upgrade == 'y':
        create_openai_tts_upgrade()
        print(f"\n🎉 Upgrade ready! The AI voices sound like real humans.")
    else:
        print("👍 You can upgrade later for better voice quality")

if __name__ == "__main__":
    main()

