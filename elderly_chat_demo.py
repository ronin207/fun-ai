#!/usr/bin/env python3
"""
Simple Elderly Care Chat Demo
Interactive chat companion for nursing home residents
"""

import os
import logging
from dotenv import load_dotenv
from elderly_care_profiles import ElderlyVoiceAgent

# Load environment variables
load_dotenv()

def create_resident_chat_session():
    """Create an interactive chat session with an elderly resident"""
    print("🏥 ELDERLY CARE VOICE COMPANION")
    print("=" * 50)
    print("Setting up a caring conversation companion for nursing home residents\n")
    
    # Get resident information
    resident_name = input("Enter resident's name (e.g., 'Margaret Thompson'): ").strip()
    if not resident_name:
        resident_name = "Margaret Thompson"
        print(f"Using default name: {resident_name}")
    
    print(f"\n👴 Initializing companion for {resident_name}...")
    
    try:
        # Initialize elderly care agent
        agent = ElderlyVoiceAgent(resident_name)
        
        if not agent.profile_enabled:
            print("❌ Profile system not available")
            return
        
        print(f"✅ Companion ready!")
        print(f"💭 Status: {agent.get_memory_summary()}")
        
        # Show conversation guidelines
        print(f"\n🗨️  CONVERSATION COMPANION FOR {resident_name.upper()}")
        print("=" * 60)
        print("🎯 Purpose: Provide friendly, caring conversation")
        print("💬 Style: Patient, respectful, encouraging")
        print("📋 Topics: Memories, family, hobbies, positive experiences")
        print("🚫 Avoids: Medical advice, financial topics, serious illness")
        print("💡 Type 'starter' for conversation ideas")
        print("💡 Type 'profile' to see what I know about the resident")
        print("💡 Type 'exit' to end the session\n")
        
        # Start conversation
        conversation_count = 0
        
        while True:
            try:
                user_input = input(f"{resident_name}: ").strip()
                
                if not user_input:
                    continue
                
                if user_input.lower() in ['exit', 'quit', 'goodbye', 'stop']:
                    farewell = f"It was wonderful chatting with you today, {resident_name.split()[0]}. Take care, and I hope to talk with you again soon!"
                    print(f"🤖 Companion: {farewell}")
                    break
                
                if user_input.lower() == 'starter':
                    starter = agent.get_conversation_starter()
                    print(f"💡 Conversation idea: {starter}")
                    continue
                
                if user_input.lower() == 'profile':
                    if agent.profile_enabled:
                        profile_info = agent._get_profile_summary()
                        print(f"👤 What I know: {profile_info}")
                    else:
                        print("👤 Profile information not available")
                    continue
                
                # Generate caring response
                print("🤖 Companion: ", end="", flush=True)
                response = agent.generate_response(user_input)
                
                conversation_count += 1
                
                # Update profile learning
                if agent.profile_enabled:
                    changes = agent.profile_manager.update_profile_from_conversation(
                        agent.user_id,
                        f"User: {user_input}\nAssistant: {response}"
                    )
                    if changes:
                        print(f"   📝 (Learning: {', '.join(changes)})")
                
                # Occasionally offer gentle follow-up
                if conversation_count % 3 == 0:
                    gentle_follow_up = agent.check_for_gentle_proactive()
                    if gentle_follow_up:
                        print(f"🤗 {gentle_follow_up}")
                
            except KeyboardInterrupt:
                print(f"\n\n🤖 Companion: Take care, {resident_name.split()[0]}. Have a wonderful day!")
                break
            except Exception as e:
                print(f"🤖 Companion: I'm sorry, I had a little trouble there. Could you please say that again?")
                logging.error(f"Error in conversation: {e}")
        
        # End of session summary
        print(f"\n📊 CHAT SESSION SUMMARY")
        print("=" * 30)
        print(f"Resident: {resident_name}")
        print(f"Conversations: {conversation_count}")
        
        if agent.profile_enabled:
            profile_stats = agent.profile_manager.get_profile_stats(agent.user_id)
            print(f"Interests learned: {profile_stats['interests_count']}")
            print(f"Profile updates: {profile_stats['total_changes']}")
        
        print("Session completed successfully! 👋")
        
    except Exception as e:
        print(f"❌ Error setting up companion: {e}")

def main():
    """Main demo function"""
    if not os.getenv("OPENAI_API_KEY"):
        print("Error: OPENAI_API_KEY environment variable is required")
        print("Please set your OpenAI API key in the .env file")
        return
    
    # Set up logging
    logging.basicConfig(level=logging.WARNING, format='%(levelname)s: %(message)s')
    
    print("🏥 NURSING HOME VOICE COMPANION SYSTEM")
    print("Providing caring conversation for elderly residents")
    print("=" * 55)
    
    try:
        create_resident_chat_session()
        
        print(f"\n💡 NEXT DEVELOPMENT STEPS:")
        print("1. ✅ Basic conversation companion (completed)")
        print("2. 🔄 Integration with nursing staff systems")
        print("3. 🔔 Medication reminder features")
        print("4. 🚨 Emergency detection capabilities")
        print("5. 👨‍⚕️ Nurse handoff and reporting")
        print("6. 👪 Family communication updates")
        
    except KeyboardInterrupt:
        print("\n\nProgram interrupted. Take care! 👋")
    except Exception as e:
        print(f"Program error: {e}")

if __name__ == "__main__":
    main()

