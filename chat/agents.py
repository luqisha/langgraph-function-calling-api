import json
from typing import Any, List, TypedDict
from langchain_core.messages import HumanMessage, AIMessage, ToolMessage
from langgraph.graph import StateGraph, END
from .llm import get_llm_response
from .tools import TOOL_SCHEMAS, TOOLS
from .prompts import TOOL_SYSTEM_PROMPT


class AgentState(TypedDict):
    """State for the agent."""
    messages: List[Any]


def create_agent_graph():
    """Create the LangGraph agent for function calling.
    Returns:
        The compiled LangGraph agent.
    """

    # Define the nodes
    def call_model(state: AgentState) -> AgentState:
        """Call the LLM to get a response with potential tool calls.
        The LLM decides whether tools are needed or not.
        Args:
            state: The current state of the agent.
        Returns:
            The updated state of the agent.
        """
        messages = state["messages"]

        # Get the last user message
        user_message = messages[-1].content

        try:
            # Get response from LLM
            response = get_llm_response(TOOL_SYSTEM_PROMPT, user_message)

            if response and len(response) > 0:
                tool_calls = response.get("tool_calls")
                content = response.get("content")

                if tool_calls:
                    # LLM decided to use tools
                    ai_message = AIMessage(content="")
                    ai_message.tool_calls = tool_calls
                    return {"messages": messages + [ai_message]}
                else:
                    # LLM decided not to use tools, return the content
                    ai_message = AIMessage(content=content)
                    return {"messages": messages + [ai_message]}

        except Exception as e:
            # If the request fails, return error message
            error_message = f"Error occurred: {str(e)}"
            ai_message = AIMessage(content=error_message)
            return {"messages": messages + [ai_message]}

    def call_tools(state: AgentState) -> AgentState:
        """Execute the tools and return results.
        Args:
            state: The current state of the agent.
        Returns:
            The updated state of the agent.
        """
        messages = state["messages"]
        last_message = messages[-1]

        # Execute tools directly
        tool_results = []
        for tool_call in last_message.tool_calls:
            try:
                # Extract tool call information
                tool_name = tool_call["function"]["name"]
                tool_args = json.loads(tool_call["function"]["arguments"])
                tool_call_id = tool_call["id"]

                # Find and execute the tool using TOOL_SCHEMAS
                for tool_def in TOOL_SCHEMAS:
                    if tool_def.get("function", {}).get("name") == tool_name:
                        try:
                            # Get the original tool from TOOLS list
                            for tool in TOOLS:
                                if tool.name == tool_name:
                                    # Execute the regular Python function directly
                                    result = tool.func(**tool_args)
                                    break
                            else:
                                # Fallback if tool not found
                                result = f"Tool {tool_name} not found"

                            tool_results.append(
                                ToolMessage(
                                    content=str(result),
                                    tool_call_id=tool_call_id
                                )
                            )
                        except Exception as e:
                            # Handle tool execution errors
                            error_msg = f"Error executing {tool_name}: {str(e)}"
                            tool_results.append(
                                ToolMessage(
                                    content=error_msg,
                                    tool_call_id=tool_call_id
                                )
                            )
                        break

            except Exception as e:
                # Handle parsing errors
                error_msg = f"Error parsing tool call: {str(e)}"
                tool_results.append(
                    ToolMessage(
                        content=error_msg,
                        tool_call_id=tool_call["id"]
                    )
                )

        return {"messages": messages + tool_results}

    # Define the conditional edge
    def should_continue(state: AgentState) -> str:
        """Determine if we should continue or end."""
        last_message = state["messages"][-1]

        # If the last message is from a tool then end
        if isinstance(last_message, ToolMessage):
            return END

        # If the last message is from the AI and contains tool calls then continue
        if isinstance(last_message, AIMessage) and last_message.tool_calls:
            return "call_tools"

        # Otherwise end
        return END

    # Create the graph
    workflow = StateGraph(AgentState)

    # Add nodes
    workflow.add_node("call_model", call_model)
    workflow.add_node("call_tools", call_tools)

    # Set entry point
    workflow.set_entry_point("call_model")

    # Add edges
    workflow.add_conditional_edges(
        "call_model",
        should_continue,
        {
            "call_tools": "call_tools",
            END: END
        }
    )
    workflow.add_edge("call_tools", END)

    return workflow.compile()


def run_agent_with_tools(user_message: str) -> str:
    """Run the agent with tools for a given user message."""
    agent = create_agent_graph()

    # Initialize state
    initial_state = {
        "messages": [HumanMessage(content=user_message)]
    }

    # Run the agent
    result = agent.invoke(initial_state)

    # Get the final response
    messages = result["messages"]

    # Find the last tool result or AI message
    for msg in reversed(messages):
        if isinstance(msg, ToolMessage) or isinstance(msg, AIMessage):
            content = msg.content

            if content.startswith("Error"):
                raise Exception(content)

            return content

    return "Sorry, couldn't process the request."
