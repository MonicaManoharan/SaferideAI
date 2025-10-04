def chatbot_reply(user_input: str) -> str:
    """
    Rule-based emergency chatbot for SafeRide AI.
    Args:
        user_input (str): User's message
    Returns:
        str: Chatbot's reply
    """
    user_input = user_input.lower().strip()

    # Accident-related responses
    if "accident" in user_input:
        return ("🚨 If you witness an accident:\n"
                "1. Ensure your own safety first.\n"
                "2. Call emergency services (Ambulance: 108, Police: 100).\n"
                "3. Provide first aid if trained.\n"
                "4. Stay calm and assist authorities when they arrive.")

    # Helmet-related responses
    if "helmet" in user_input or "without helmet" in user_input:
        return ("🪖 Helmet Safety:\n"
                "Riding without a helmet increases the risk of fatal injuries.\n"
                "Always wear a helmet and ensure it is properly strapped.")

    # Emergency numbers
    if "emergency" in user_input or "help" in user_input:
        return ("📞 Emergency Numbers in India:\n"
                "- 🚓 Police: 100\n"
                "- 🚑 Ambulance: 108\n"
                "- 🔥 Fire: 101")

    # General greetings
    if "hi" in user_input or "hello" in user_input:
        return "👋 Hello! I am SafeRide AI Assistant. How can I help you today?"

    # Default fallback
    return "🤖 I am not sure about that. Please contact emergency services if urgent."
