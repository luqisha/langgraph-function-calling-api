# Default system prompt for general chat
DEFAULT_SYSTEM_PROMPT = """You are a helpful AI assistant. Provide clear, concise, and helpful responses to user queries."""

# System prompt for tool usage
TOOL_SYSTEM_PROMPT = """
You are a helpful assistant that can answer questions and help with tasks.
If the user asks for the current time, you should use the get_current_time tool.
If the user asks anything about the weather, you should use the get_current_weather tool.
For any other question, you should respond with a helpful answer.
"""
