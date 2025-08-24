from groq import Groq
from django.conf import settings
from .tools import TOOL_SCHEMAS


def get_llm_response(system_prompt: str, user_prompt: str) -> dict:
    """Get a response from Groq inference API.
    Args:
        system_prompt: The system prompt to send to the LLM.
        user_prompt: The user prompt to send to the LLM.
    Returns:
        A dictionary with the response data in a clean format.
    """

    try:
        # Initialize Groq client
        client = Groq(api_key=settings.GROQ_API_KEY)

        # Create chat completion using Groq with tools
        chat_completion = client.chat.completions.create(
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            model=settings.GROQ_LLM_MODEL,
            tools=TOOL_SCHEMAS,
            tool_choice="auto",
            max_tokens=1000,
            temperature=0.1,
            top_p=0.95
        )

        # Extract the completion result
        completion_result = chat_completion.choices[0]

        # Convert to the response data to a clean dictionary format
        response_data = {
            "role": completion_result.message.role,
            "content": completion_result.message.content,
            "tool_calls": None
        }

        # Format and add the tool calls to the response data if they exist
        if hasattr(completion_result.message, 'tool_calls') and completion_result.message.tool_calls:
            response_data["tool_calls"] = []
            for tool_call in completion_result.message.tool_calls:
                formatted_tool_call = {
                    "id": tool_call.id,
                    "function": {
                        "name": tool_call.function.name,
                        "arguments": tool_call.function.arguments
                    },
                    "type": tool_call.type
                }
                response_data["tool_calls"].append(formatted_tool_call)

        return response_data

    except Exception as e:
        raise Exception(f"LLM API error: {str(e)}")
