#!/usr/bin/env python3
"""
Improved Speech Recognition with Better Pause Detection
Solves the problem of cutting off users mid-sentence
"""

import speech_recognition as sr
import time
import os
from typing import Optional, Tuple
import threading
import queue

class ImprovedSpeechRecognizer:
    """Enhanced speech recognizer that waits for natural pauses"""
    
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        
        # Configure recognizer for better pause detection
        self.recognizer.energy_threshold = 300  # Minimum audio energy to consider speech
        self.recognizer.dynamic_energy_threshold = True  # Auto-adjust energy threshold
        self.recognizer.pause_threshold = 0.8  # Seconds of quiet to consider pause
        self.recognizer.phrase_threshold = 0.3  # Minimum seconds of speaking before we consider it speech
        self.recognizer.non_speaking_duration = 0.5  # How long to wait before stopping
        
        print("🎤 Improved speech recognizer initialized with better pause detection")
    
    def listen_with_pause_detection(self, 
                                  initial_timeout: int = 10,
                                  max_phrase_time: int = 30,
                                  pause_threshold: float = 1.5) -> Optional[str]:
        """
        Listen for speech with intelligent pause detection
        
        Args:
            initial_timeout: How long to wait for speech to start (seconds)
            max_phrase_time: Maximum time to listen for one phrase (seconds) 
            pause_threshold: How long a pause indicates user is done (seconds)
        """
        try:
            print("🎤 Listening... (speak naturally, I'll wait for your pauses)")
            
            # Adjust for ambient noise
            with self.microphone as source:
                print("🔧 Adjusting for background noise...")
                self.recognizer.adjust_for_ambient_noise(source, duration=1.0)
            
            # Listen with improved settings
            with self.microphone as source:
                try:
                    # Use longer timeouts and better pause detection
                    audio = self.recognizer.listen(
                        source,
                        timeout=initial_timeout,  # Wait longer for speech to start
                        phrase_time_limit=max_phrase_time,  # Allow longer phrases
                    )
                    
                    print("🎯 Processing your speech...")
                    
                    # Convert to text
                    language = os.getenv("ASR_LANGUAGE", "en-US")
                    text = self.recognizer.recognize_google(audio, language=language)
                    
                    print(f"✅ You said: {text}")
                    return text
                    
                except sr.WaitTimeoutError:
                    print("⏱️  No speech detected within timeout")
                    return None
                    
        except sr.UnknownValueError:
            print("🤔 Sorry, I couldn't understand that. Could you repeat?")
            return None
        except sr.RequestError as e:
            print(f"❌ Speech recognition error: {e}")
            return None
        except Exception as e:
            print(f"❌ Unexpected error: {e}")
            return None
    
    def listen_with_manual_stop(self, max_listening_time: int = 60) -> Optional[str]:
        """
        Listen continuously until user stops speaking for a while
        Uses a more sophisticated approach with real-time audio monitoring
        """
        print("🎤 Advanced listening mode - speak naturally, I'll detect when you're done")
        print("💡 Pro tip: Pause briefly between thoughts, take your time!")
        
        try:
            with self.microphone as source:
                print("🔧 Calibrating microphone...")
                self.recognizer.adjust_for_ambient_noise(source, duration=1.0)
                print("✅ Ready! Start speaking...")
                
                # Listen for up to max_listening_time seconds total
                audio = self.recognizer.listen(
                    source,
                    timeout=15,  # Wait up to 15 seconds for speech to start
                    phrase_time_limit=max_listening_time  # Allow very long phrases
                )
                
                print("🎯 Processing your complete message...")
                
                # Convert to text
                language = os.getenv("ASR_LANGUAGE", "en-US")
                text = self.recognizer.recognize_google(audio, language=language)
                
                print(f"✅ Complete message: {text}")
                return text
                
        except sr.WaitTimeoutError:
            print("⏱️  Listening timeout - no speech detected")
            return None
        except sr.UnknownValueError:
            print("🤔 I heard you speaking but couldn't make out the words. Try again?")
            return None
        except sr.RequestError as e:
            print(f"❌ Speech recognition service error: {e}")
            return None
        except Exception as e:
            print(f"❌ Unexpected error: {e}")
            return None

class ConfigurableVoiceSettings:
    """Allows users to adjust listening sensitivity"""
    
    def __init__(self):
        self.settings = {
            'energy_threshold': int(os.getenv('VOICE_ENERGY_THRESHOLD', '300')),
            'pause_threshold': float(os.getenv('VOICE_PAUSE_THRESHOLD', '1.2')),
            'phrase_threshold': float(os.getenv('VOICE_PHRASE_THRESHOLD', '0.3')),
            'initial_timeout': int(os.getenv('VOICE_INITIAL_TIMEOUT', '10')),
            'max_phrase_time': int(os.getenv('VOICE_MAX_PHRASE_TIME', '30')),
        }
    
    def get_setting(self, key: str):
        return self.settings.get(key)
    
    def update_setting(self, key: str, value):
        if key in self.settings:
            self.settings[key] = value
            print(f"🔧 Updated {key} to {value}")
        else:
            print(f"❌ Unknown setting: {key}")
    
    def show_settings(self):
        print("🎛️  Current Voice Settings:")
        for key, value in self.settings.items():
            print(f"   {key}: {value}")
    
    def apply_to_recognizer(self, recognizer: sr.Recognizer):
        """Apply current settings to a speech recognizer"""
        recognizer.energy_threshold = self.settings['energy_threshold']
        recognizer.pause_threshold = self.settings['pause_threshold'] 
        recognizer.phrase_threshold = self.settings['phrase_threshold']

def test_improved_listening():
    """Test the improved listening system"""
    print("🧪 Testing Improved Speech Recognition")
    print("=" * 50)
    
    # Create improved recognizer
    improved_rec = ImprovedSpeechRecognizer()
    settings = ConfigurableVoiceSettings()
    
    print("Choose listening mode:")
    print("1. Standard improved (waits for natural pauses)")
    print("2. Patient mode (waits longer for complete thoughts)")
    print("3. Show/adjust settings")
    
    while True:
        choice = input("\nEnter choice (1-3, or 'quit'): ").strip()
        
        if choice.lower() in ['quit', 'exit']:
            print("👋 Testing complete!")
            break
            
        elif choice == '1':
            print("\n🎤 Standard improved listening mode")
            result = improved_rec.listen_with_pause_detection()
            if result:
                print(f"📝 Captured: '{result}'")
            
        elif choice == '2':
            print("\n🎤 Patient listening mode (up to 60 seconds)")
            result = improved_rec.listen_with_manual_stop(max_listening_time=60)
            if result:
                print(f"📝 Captured: '{result}'")
                
        elif choice == '3':
            settings.show_settings()
            print("\nAdjust settings? (press Enter to skip)")
            setting_name = input("Setting name: ").strip()
            if setting_name:
                try:
                    if setting_name in ['energy_threshold', 'initial_timeout', 'max_phrase_time']:
                        new_value = int(input(f"New value for {setting_name}: "))
                    else:
                        new_value = float(input(f"New value for {setting_name}: "))
                    settings.update_setting(setting_name, new_value)
                except ValueError:
                    print("❌ Invalid value")
        else:
            print("❌ Invalid choice")

if __name__ == "__main__":
    test_improved_listening()

