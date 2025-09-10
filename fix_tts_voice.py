#!/usr/bin/env python3
"""
TTS Voice Diagnostics and Fix
Helps diagnose and fix voice quality and audio output issues
"""

import pyttsx3
import os
import platform

def test_audio_output():
    """Test basic audio output"""
    print("🔊 Testing audio output...")
    
    try:
        engine = pyttsx3.init()
        
        # Test basic speech
        print("Testing: 'Hello, this is a test'")
        engine.say("Hello, this is a test")
        engine.runAndWait()
        
        return True
    except Exception as e:
        print(f"❌ Audio test failed: {e}")
        return False

def list_available_voices():
    """List all available TTS voices"""
    print("🎤 Available TTS Voices:")
    print("=" * 40)
    
    try:
        engine = pyttsx3.init()
        voices = engine.getProperty('voices')
        
        if not voices:
            print("❌ No voices found!")
            return []
        
        for i, voice in enumerate(voices):
            name = getattr(voice, 'name', 'Unknown')
            lang = getattr(voice, 'languages', ['Unknown'])
            gender = getattr(voice, 'gender', 'Unknown')
            age = getattr(voice, 'age', 'Unknown')
            
            print(f"{i}: {name}")
            print(f"   Languages: {lang}")
            print(f"   Gender: {gender}, Age: {age}")
            print()
        
        return voices
    except Exception as e:
        print(f"❌ Error listing voices: {e}")
        return []

def test_voice(voice_id):
    """Test a specific voice"""
    try:
        engine = pyttsx3.init()
        voices = engine.getProperty('voices')
        
        if voice_id >= len(voices):
            print(f"❌ Voice ID {voice_id} not available")
            return False
        
        # Configure voice
        engine.setProperty('voice', voices[voice_id].id)
        engine.setProperty('rate', 200)  # Slower, clearer speech
        engine.setProperty('volume', 0.9)
        
        # Test speech
        test_text = "Hello! I'm your voice assistant. How does this voice sound?"
        print(f"🎤 Testing voice {voice_id}: {voices[voice_id].name}")
        engine.say(test_text)
        engine.runAndWait()
        
        return True
    except Exception as e:
        print(f"❌ Voice test failed: {e}")
        return False

def find_best_voice():
    """Find the best available voice for the system"""
    voices = list_available_voices()
    
    if not voices:
        return None
    
    # Preferences for different systems
    system = platform.system()
    
    if system == "Darwin":  # macOS
        # Look for better voices on macOS
        preferred_names = [
            "Alex",           # Natural male voice
            "Samantha",       # Natural female voice  
            "Victoria",       # High quality female
            "Daniel",         # High quality male
            "Fiona",          # Scottish female
            "Karen",          # Australian female
        ]
    elif system == "Windows":
        preferred_names = [
            "Zira",           # Clear female
            "David",          # Clear male
            "Hazel",          # UK female
        ]
    else:  # Linux
        preferred_names = [
            "english",
            "default"
        ]
    
    # Find preferred voices
    for pref_name in preferred_names:
        for i, voice in enumerate(voices):
            if pref_name.lower() in voice.name.lower():
                print(f"✅ Found preferred voice: {voice.name} (ID: {i})")
                return i
    
    # Fallback: find first non-robotic sounding voice
    for i, voice in enumerate(voices):
        name = voice.name.lower()
        if any(word in name for word in ['alex', 'samantha', 'victoria', 'daniel', 'zira', 'david']):
            print(f"✅ Found good voice: {voice.name} (ID: {i})")
            return i
    
    print("⚠️  Using default voice (ID: 0)")
    return 0

def interactive_voice_selection():
    """Interactive voice selection"""
    voices = list_available_voices()
    
    if not voices:
        print("❌ No voices available")
        return None
    
    while True:
        try:
            print(f"\n🎤 Voice Selection (0-{len(voices)-1}, 'auto', 'q' to quit):")
            choice = input("Enter voice ID to test (or 'auto' for best): ").strip().lower()
            
            if choice == 'q':
                break
            elif choice == 'auto':
                best_voice = find_best_voice()
                if best_voice is not None:
                    test_voice(best_voice)
                    use_voice = input(f"Use voice {best_voice}? (y/n): ").strip().lower()
                    if use_voice == 'y':
                        return best_voice
            else:
                voice_id = int(choice)
                if 0 <= voice_id < len(voices):
                    test_voice(voice_id)
                    use_voice = input(f"Use voice {voice_id}? (y/n): ").strip().lower()
                    if use_voice == 'y':
                        return voice_id
                else:
                    print(f"❌ Invalid voice ID. Must be 0-{len(voices)-1}")
        except ValueError:
            print("❌ Invalid input. Enter a number, 'auto', or 'q'")
        except KeyboardInterrupt:
            break
    
    return None

def update_env_file(voice_id):
    """Update .env file with the selected voice"""
    env_file = ".env"
    
    try:
        # Read existing .env file
        env_lines = []
        if os.path.exists(env_file):
            with open(env_file, 'r') as f:
                env_lines = f.readlines()
        
        # Update or add TTS_VOICE_ID
        voice_line = f"TTS_VOICE_ID={voice_id}\n"
        voice_updated = False
        
        for i, line in enumerate(env_lines):
            if line.startswith("TTS_VOICE_ID="):
                env_lines[i] = voice_line
                voice_updated = True
                break
        
        if not voice_updated:
            env_lines.append(voice_line)
        
        # Write back to .env file
        with open(env_file, 'w') as f:
            f.writelines(env_lines)
        
        print(f"✅ Updated {env_file} with TTS_VOICE_ID={voice_id}")
        
    except Exception as e:
        print(f"⚠️  Could not update .env file: {e}")
        print(f"💡 Manually add this line to your .env file: TTS_VOICE_ID={voice_id}")

def fix_audio_issues():
    """Diagnose and fix common audio issues"""
    print("🔧 AUDIO DIAGNOSTICS")
    print("=" * 30)
    
    system = platform.system()
    
    if system == "Darwin":  # macOS
        print("💡 macOS Audio Tips:")
        print("1. Check System Preferences > Sound > Output")
        print("2. Make sure correct speakers/headphones are selected")
        print("3. Check volume levels")
        print("4. Try different audio devices if available")
        
    elif system == "Windows":
        print("💡 Windows Audio Tips:")
        print("1. Check Windows Sound Settings")
        print("2. Ensure default playback device is correct")
        print("3. Check volume mixer")
        print("4. Update audio drivers if needed")
        
    else:  # Linux
        print("💡 Linux Audio Tips:")
        print("1. Check PulseAudio/ALSA settings")
        print("2. Test: speaker-test -t wav -c 2")
        print("3. Install: sudo apt-get install espeak espeak-data")
        print("4. Check audio permissions")

def main():
    """Main diagnostic and fix routine"""
    print("🎤 TTS VOICE DIAGNOSTICS & FIX")
    print("=" * 40)
    print("This tool will help fix voice quality and audio output issues\n")
    
    # Step 1: Test basic audio
    if not test_audio_output():
        print("\n❌ Basic audio test failed!")
        fix_audio_issues()
        return
    
    print("\n✅ Basic audio working!")
    
    # Step 2: Voice selection
    print(f"\n🎤 Current voice issues:")
    print("- Default voice sounds robotic/poor quality")
    print("- Need to select a better voice\n")
    
    selected_voice = interactive_voice_selection()
    
    if selected_voice is not None:
        # Step 3: Update configuration
        update_env_file(selected_voice)
        
        print(f"\n🎉 VOICE CONFIGURATION COMPLETE!")
        print(f"Selected voice ID: {selected_voice}")
        print(f"\n💡 Next steps:")
        print("1. Restart your voice agent: python demo.py")
        print("2. Choose 'Full voice mode'")
        print("3. Your agent should now sound much better!")
        
    else:
        print("\n⚠️  No voice selected. Using default voice.")
        
    print(f"\n🔧 Additional Tips:")
    print("- Make sure your speakers/headphones volume is up")
    print("- Try using headphones if speakers aren't working")
    print("- Restart the voice agent after making changes")

if __name__ == "__main__":
    main()

