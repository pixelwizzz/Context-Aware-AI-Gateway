import re


def sanitize_input(text: str) -> str:
    """Basic NLP sanitization: remove excessive whitespace and special characters"""
    clean_text = re.sub(r'\s+', ' ', text)  # Remove extra spaces
    clean_text = re.sub(r'[^\w\s.,!?\'-]', '', clean_text)  # Keep basic punctuation
    return clean_text.strip()


def build_system_prompt(intent: str, clean_text: str) -> str:
    """Injects the sanitized text into a highly optimized context template"""
    templates = {
        "coding": f"You are an expert Staff Engineer. Review the following logic and provide optimal code: '{clean_text}'",
        "summary": f"You are a technical writer. Summarize this concept in 3 bullet points: '{clean_text}'",
        "general": f"Provide a clear, factual answer to the following query: '{clean_text}'"
    }

    # Default to general if intent is unknown
    return templates.get(intent, templates["general"])


def process_through_gateway(user_input: str, intent: str) -> dict:
    """The main pipeline"""
    # 1. Sanitize
    clean_text = sanitize_input(user_input)

    # 2. Build the optimized prompt
    final_prompt = build_system_prompt(intent, clean_text)

    # 3. MOCK API CALL (In reality, you'd send 'final_prompt' to OpenAI/Gemini here)
    mock_response = f"Simulated AI processing for intent: [{intent.upper()}]"

    return {
        "optimized_prompt": final_prompt,
        "mock_ai_response": mock_response
    }