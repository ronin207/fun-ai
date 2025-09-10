#!/usr/bin/env python3
"""
Interactive Demo: Different User Personas
Showcases how the voice agent adapts to different user profiles
"""

import os
import logging
from dotenv import load_dotenv
from voice_agent import VoiceAgent
from user_profile import UserProfile, ConversationStyle, DomainConsents, SafetyOverrides, ProactivityLevel

# Load environment variables
load_dotenv()

def create_personas():
    """Create distinct user personas for demonstration"""
    personas = {}
    
    # Dr. Sarah - Formal Business Professional
    personas["dr_sarah"] = {
        "profile": UserProfile(
            user_id="dr_sarah_demo",
            name="Dr. Sarah Johnson",
            interests=["business strategy", "leadership", "finance", "networking"],
            style=ConversationStyle(
                formality="formal",
                concise=False,
                emoji_use=False,
                humor_level="none"
            ),
            proactivity_level=ProactivityLevel.LOW,
            domain_consents=DomainConsents(
                preferences=True, work=True, personal=False, interests=True,
                health=False, finance=True, location=False
            ),
            safety_overrides=SafetyOverrides(
                avoid_topics=["personal", "health"],
                content_filter_level="strict"
            )
        ),
        "test_inputs": [
            "I'm evaluating strategic partnerships for our quarterly growth initiative",
            "What methodologies would you recommend for leadership development?",
            "I need to present ROI analysis to the board next week"
        ]
    }
    
    # Morgan - Creative & Friendly
    personas["morgan"] = {
        "profile": UserProfile(
            user_id="morgan_demo",
            name="Morgan",
            interests=["art", "photography", "music", "cooking"],
            style=ConversationStyle(
                formality="friendly",
                concise=False,
                emoji_use=True,
                humor_level="high"
            ),
            proactivity_level=ProactivityLevel.NORMAL,
            domain_consents=DomainConsents(
                preferences=True, work=False, personal=False, interests=True,
                health=False, finance=False, location=False
            ),
            safety_overrides=SafetyOverrides(
                avoid_topics=["work", "finance", "health", "personal"],
                content_filter_level="normal"
            )
        ),
        "test_inputs": [
            "I'm experimenting with macro photography of flowers",
            "Just discovered this amazing jazz fusion album",
            "Trying to perfect my homemade pasta recipe"
        ]
    }
    
    # Jamie - Curious Student
    personas["jamie"] = {
        "profile": UserProfile(
            user_id="jamie_demo",
            name="Jamie",
            interests=["learning", "science", "travel", "languages"],
            style=ConversationStyle(
                formality="casual",
                concise=False,
                emoji_use=True,
                humor_level="light"
            ),
            proactivity_level=ProactivityLevel.HIGH,
            domain_consents=DomainConsents(
                preferences=True, work=True, personal=True, interests=True,
                health=True, finance=False, location=True
            )
        ),
        "test_inputs": [
            "I'm studying quantum physics and it's blowing my mind",
            "Planning a backpacking trip through Europe this summer",
            "Learning Mandarin - the tones are so challenging!"
        ]
    }
    
    return personas

def demo_persona(persona_name, persona_data):
    """Demonstrate a specific user persona"""
    print(f"\n{'='*60}")
    print(f"🎭 PERSONA DEMO: {persona_data['profile'].name}")
    print(f"{'='*60}")
    
    profile = persona_data['profile']
    
    # Display persona characteristics
    print(f"👤 Profile: {profile.name}")
    print(f"🗣️  Style: {profile.style.formality}, {'concise' if profile.style.concise else 'detailed'}")
    print(f"😊 Emojis: {'Yes' if profile.style.emoji_use else 'No'}")
    print(f"😄 Humor: {profile.style.humor_level}")
    print(f"🤖 Proactivity: {profile.proactivity_level.name}")
    print(f"🔒 Privacy: {len(profile.domain_consents.get_allowed_domains())} allowed domains")
    print(f"🚫 Avoids: {', '.join(profile.safety_overrides.avoid_topics) if profile.safety_overrides.avoid_topics else 'None'}")
    
    try:
        # Initialize agent for this persona
        agent = VoiceAgent(user_id=profile.user_id)
        
        if not agent.profile_enabled:
            print("❌ Profile system not available")
            return
        
        # Set the profile
        agent.profile_manager.save_profile(profile, "demo_setup")
        agent.user_profile = profile
        
        print(f"\n💭 Agent Status: {agent.get_memory_summary()}")
        print(f"\n🎯 Testing {len(persona_data['test_inputs'])} scenarios...")
        
        # Test each input for this persona
        for i, test_input in enumerate(persona_data['test_inputs'], 1):
            print(f"\n--- Scenario {i} ---")
            print(f"👤 {profile.name}: {test_input}")
            
            # Generate response
            response = agent.generate_response(test_input)
            print(f"🤖 Agent: {response}")
            
            # Update profile based on conversation
            if agent.profile_enabled:
                changes = agent.profile_manager.update_profile_from_conversation(
                    profile.user_id,
                    f"User: {test_input}\nAssistant: {response}"
                )
                if changes:
                    print(f"📝 Profile updated: {', '.join(changes)}")
        
        # Show final profile stats
        profile_stats = agent.profile_manager.get_profile_stats(profile.user_id)
        print(f"\n📊 Final Profile Stats:")
        print(f"- Interests: {profile_stats['interests_count']}")
        print(f"- Profile updates: {profile_stats['total_changes']}")
        print(f"- Version: {profile_stats['version']}")
        
    except Exception as e:
        print(f"❌ Error in persona demo: {e}")

def interactive_persona_selector():
    """Interactive demo with persona selection"""
    personas = create_personas()
    
    print("🎭 USER PERSONA DEMONSTRATION")
    print("=" * 50)
    print("See how the voice agent adapts to different user types!\n")
    
    while True:
        print("Available personas:")
        print("1. Dr. Sarah Johnson - Formal Business Professional")
        print("2. Morgan - Creative & Friendly Artist")  
        print("3. Jamie - Curious Student")
        print("4. Compare All Personas")
        print("5. Exit")
        
        choice = input("\nSelect a persona (1-5): ").strip()
        
        if choice == "1":
            demo_persona("dr_sarah", personas["dr_sarah"])
        elif choice == "2":
            demo_persona("morgan", personas["morgan"])
        elif choice == "3":
            demo_persona("jamie", personas["jamie"])
        elif choice == "4":
            # Quick comparison demo
            print(f"\n{'='*60}")
            print("🔄 QUICK COMPARISON: Same Input, Different Personas")
            print(f"{'='*60}")
            
            test_input = "I'm working on something new and could use some advice"
            
            for persona_name, persona_data in personas.items():
                print(f"\n--- {persona_data['profile'].name} ---")
                try:
                    agent = VoiceAgent(user_id=persona_data['profile'].user_id)
                    if agent.profile_enabled:
                        agent.profile_manager.save_profile(persona_data['profile'], "comparison_demo")
                        agent.user_profile = persona_data['profile']
                        response = agent.generate_response(test_input)
                        print(f"🤖 {response}")
                except Exception as e:
                    print(f"❌ Error: {e}")
        elif choice == "5":
            print("Thanks for exploring user personas! 👋")
            break
        else:
            print("Invalid choice. Please select 1-5.")

def main():
    """Main demo function"""
    if not os.getenv("OPENAI_API_KEY"):
        print("Error: OPENAI_API_KEY environment variable is required")
        return
    
    # Set up logging
    logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
    
    print("🚀 Voice Agent Persona Demo")
    print("Showcasing personalized AI interactions\n")
    
    try:
        interactive_persona_selector()
    except KeyboardInterrupt:
        print("\n\nDemo interrupted. Goodbye! 👋")
    except Exception as e:
        print(f"Demo error: {e}")

if __name__ == "__main__":
    main()
