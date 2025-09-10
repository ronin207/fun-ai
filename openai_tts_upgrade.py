#!/usr/bin/env python3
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
