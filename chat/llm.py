from groq import Groq
from django.conf import settings


def get_llm_response(system_prompt: str, user_prompt: str) -> str:
    """Get a response from Groq inference API.
    Args:
        system_prompt: The system prompt to send to the LLM.
        user_prompt: The user prompt to send to the LLM.
    Returns:
        The response from the LLM.
    """

    # Initialize Groq client
    client = Groq(api_key=settings.GROQ_API_KEY)

    try:
        # Create chat completion using Groq
        chat_completion = client.chat.completions.create(
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            model=settings.GROQ_LLM_MODEL,
            max_tokens=1000,
            temperature=0.1,
            top_p=0.95
        )

        # Extract the response content
        response_text = chat_completion.choices[0].message.content.strip()
        return response_text

    except Exception as e:
        raise Exception(f"LLM API error: {str(e)}")
