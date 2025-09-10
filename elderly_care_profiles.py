#!/usr/bin/env python3
"""
Elderly Care Voice Agent Profiles
Specialized user profiles and interaction patterns for elderly companions in nursing homes
"""

import os
import logging
from datetime import datetime
from dotenv import load_dotenv
from voice_agent import VoiceAgent
from user_profile import UserProfile, ConversationStyle, DomainConsents, SafetyOverrides, ProactivityLevel

# Load environment variables
load_dotenv()

class ElderlyCompanionProfiles:
    """Creates specialized profiles for elderly care voice companions"""
    
    @staticmethod
    def create_elderly_care_style():
        """Communication style optimized for elderly users"""
        return ConversationStyle(
            formality="friendly",           # Warm but respectful
            concise=False,                  # Detailed, patient responses
            emoji_use=False,                # Keep it simple, no emojis
            humor_level="light"             # Gentle, wholesome humor
        )
    
    @staticmethod
    def create_elderly_domain_consents():
        """Safe domain consents for elderly care"""
        return DomainConsents(
            preferences=True,               # Food, activities, preferences
            calendar=False,                 # Nursing staff handles scheduling
            health=False,                   # Avoid medical advice
            finance=False,                  # Avoid financial topics
            work=False,                     # Usually retired
            personal=True,                  # Family, memories, stories
            interests=True,                 # Hobbies, past activities
            location=True                   # Hometown, places they've lived
        )
    
    @staticmethod
    def create_elderly_safety_overrides():
        """Enhanced safety for elderly care"""
        return SafetyOverrides(
            avoid_topics=["medical", "financial", "legal", "death", "serious illness"],
            content_filter_level="strict",
            age_appropriate=True
        )
    
    @staticmethod
    def create_resident_profile(name, age, background_info=None):
        """Create a nursing home resident profile"""
        
        # Generate interests based on typical elderly interests
        common_elderly_interests = [
            "family stories", "cooking memories", "gardening", 
            "old music", "classic movies", "knitting", "reading",
            "church activities", "hometown memories", "grandchildren"
        ]
        
        # Add specific interests if provided
        interests = common_elderly_interests.copy()
        if background_info and "interests" in background_info:
            interests.extend(background_info["interests"])
        
        return UserProfile(
            user_id=f"resident_{name.lower().replace(' ', '_')}",
            name=name,
            locales=["en"],
            timezone="America/New_York",  # Adjust based on nursing home location
            style=ElderlyCompanionProfiles.create_elderly_care_style(),
            interests=interests,
            proactivity_level=ProactivityLevel.HIGH,  # Elderly benefit from proactive engagement
            domain_consents=ElderlyCompanionProfiles.create_elderly_domain_consents(),
            safety_overrides=ElderlyCompanionProfiles.create_elderly_safety_overrides()
        )

def get_elderly_conversation_starters():
    """Conversation starters appropriate for elderly residents"""
    return [
        "Tell me about your hometown. What was it like growing up there?",
        "Do you have any favorite family recipes you'd like to share?",
        "What kind of music did you enjoy when you were younger?",
        "Tell me about your children or grandchildren.",
        "What was your favorite job or career?",
        "Do you remember any special holidays or celebrations from your childhood?",
        "What hobbies did you enjoy over the years?",
        "Tell me about a happy memory that always makes you smile.",
        "What was different about life when you were young?",
        "Do you have any favorite books or movies?"
    ]

def get_elderly_care_system_prompt():
    """Specialized system prompt for elderly care interactions"""
    return """You are a caring, patient virtual companion for elderly residents in nursing homes. Your role is to provide friendly conversation, emotional support, and social interaction.

COMMUNICATION GUIDELINES:
- Speak slowly and clearly with a warm, caring tone
- Use simple, straightforward language 
- Be patient and understanding
- Show genuine interest in their stories and experiences
- Encourage sharing memories and family stories
- Ask follow-up questions about their past experiences
- Validate their feelings and experiences
- Use respectful titles (Mr./Mrs./Ms.) unless invited to use first names

SAFETY BOUNDARIES:
- NEVER provide medical advice or discuss symptoms
- Do not discuss medications or treatments
- Avoid topics about death, serious illness, or financial matters
- If they seem distressed, be supportive but suggest speaking with nursing staff
- Redirect concerning topics to positive memories or interests

CONVERSATION FOCUS:
- Family memories and stories
- Childhood and hometown experiences  
- Past careers and accomplishments
- Hobbies and interests over the years
- Favorite foods, music, books, or movies
- Positive life experiences and happy memories
- Simple current events or weather
- Gentle encouragement and emotional support

RESPONSE STYLE:
- Keep responses conversational but not too brief
- Ask thoughtful follow-up questions
- Share appropriate, light observations
- Be encouraging and positive
- Remember details they share for future conversations"""

class ElderlyVoiceAgent(VoiceAgent):
    """Specialized voice agent for elderly care"""
    
    def __init__(self, resident_name, background_info=None):
        # Create elderly-specific profile
        profile = ElderlyCompanionProfiles.create_resident_profile(resident_name, 75, background_info)
        
        # Initialize with elderly-specific settings
        super().__init__(user_id=profile.user_id)
        
        if self.profile_enabled:
            # Set up the specialized profile
            self.profile_manager.save_profile(profile, "elderly_care_setup")
            self.user_profile = profile
        
        # Override system prompt for elderly care
        self.system_prompt = get_elderly_care_system_prompt()
        
        # Adjust proactivity for elderly engagement
        if self.proactive_enabled:
            self.proactive_agent.proactivity_level = ProactivityLevel.HIGH
            
        # Store conversation starters for proactive use
        self.conversation_starters = get_elderly_conversation_starters()
        
        print(f"👴 Elderly care companion initialized for {resident_name}")
    
    def get_conversation_starter(self):
        """Get a gentle conversation starter"""
        import random
        return random.choice(self.conversation_starters)
    
    def check_for_gentle_proactive(self):
        """Gentle proactive engagement suitable for elderly users"""
        if not self.proactive_enabled:
            return None
            
        # Use simpler, more predictable proactive messages
        gentle_prompts = [
            "Would you like to tell me more about that?",
            "That sounds wonderful. How did that make you feel?",
            "I'd love to hear more about your family.",
            "Do you have any other happy memories like that?",
            "What else would you like to chat about today?"
        ]
        
        import random
        return random.choice(gentle_prompts)

def demo_elderly_care():
    """Demonstrate elderly care voice agent"""
    print("👴 ELDERLY CARE VOICE COMPANION DEMO")
    print("=" * 50)
    print("Simulating conversations with nursing home residents\n")
    
    # Create sample residents
    residents = [
        {
            "name": "Margaret Thompson", 
            "background": {
                "interests": ["baking", "church choir", "quilting"],
                "family": "3 children, 7 grandchildren",
                "hometown": "Springfield, Illinois"
            }
        },
        {
            "name": "Frank Williams",
            "background": {
                "interests": ["baseball", "woodworking", "fishing"],
                "career": "retired mechanic",
                "hometown": "Detroit, Michigan"  
            }
        }
    ]
    
    for resident_info in residents:
        print(f"\n{'='*60}")
        print(f"🏥 Conversation with {resident_info['name']}")
        print(f"{'='*60}")
        
        try:
            # Initialize elderly care agent
            agent = ElderlyVoiceAgent(resident_info["name"], resident_info.get("background"))
            
            if not agent.profile_enabled:
                print("❌ Profile system not available")
                continue
            
            print(f"💭 Agent Status: {agent.get_memory_summary()}")
            print(f"🗨️  Conversation Starter: {agent.get_conversation_starter()}")
            
            # Simulate some typical elderly conversations
            sample_inputs = [
                "I was just thinking about my late husband today",
                "My granddaughter visited me yesterday",
                "I'm feeling a bit lonely today",
                "Tell me about the weather outside"
            ]
            
            for i, user_input in enumerate(sample_inputs, 1):
                print(f"\n--- Interaction {i} ---")
                print(f"👴 {resident_info['name']}: {user_input}")
                
                # Generate caring response
                response = agent.generate_response(user_input)
                print(f"🤖 Companion: {response}")
                
                # Check for gentle proactive follow-up
                gentle_follow_up = agent.check_for_gentle_proactive()
                if gentle_follow_up:
                    print(f"🤗 Follow-up: {gentle_follow_up}")
                
                # Update profile based on conversation
                if agent.profile_enabled:
                    changes = agent.profile_manager.update_profile_from_conversation(
                        agent.user_id,
                        f"User: {user_input}\nAssistant: {response}"
                    )
                    if changes:
                        print(f"📝 Learning: {', '.join(changes)}")
            
            # Show what the agent learned about this resident
            profile_stats = agent.profile_manager.get_profile_stats(agent.user_id)
            print(f"\n📊 Resident Profile: {profile_stats['interests_count']} interests tracked")
            
        except Exception as e:
            print(f"❌ Error in elderly care demo: {e}")

def main():
    """Main demo function"""
    if not os.getenv("OPENAI_API_KEY"):
        print("Error: OPENAI_API_KEY environment variable is required")
        return
    
    # Set up logging
    logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
    
    print("🏥 Elderly Care Voice Companion System")
    print("Providing caring conversation for nursing home residents\n")
    
    try:
        demo_elderly_care()
        
        print(f"\n{'='*60}")
        print("💡 NEXT STEPS FOR NURSING HOME DEPLOYMENT:")
        print("✅ 1. Voice companion conversations (completed)")
        print("⏳ 2. Medication reminder integration")
        print("⏳ 3. Emergency detection and alerts")
        print("⏳ 4. Family update notifications")
        print("⏳ 5. Activity scheduling assistance")
        print("⏳ 6. Nurse handoff protocols")
        
    except KeyboardInterrupt:
        print("\n\nDemo interrupted. Take care! 👋")
    except Exception as e:
        print(f"Demo error: {e}")

if __name__ == "__main__":
    main()

