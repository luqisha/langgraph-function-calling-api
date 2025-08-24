from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .agents import run_agent_with_tools
from .models import ConversationHistory


class ChatAPIView(APIView):
    def post(self, request):
        """
        POST request to the chat API.
        Args:
            request: The request object containing the message to be sent.
        Returns:
            Response: The response object containing the message received.
            If the message is blank, it returns an error.
            If the message is not blank, it returns a response using the LLM with function calling.
        """

        user_message = request.data.get('message')

        if not user_message:
            return Response(
                {
                    "success": False,
                    "error": {
                        "code": "BLANK_MESSAGE",
                        "message": "Message cannot be blank",
                        "details": "Please provide a non-empty message"
                    }
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        try:
            # Use the LangGraph agent with function calling
            llm_response = run_agent_with_tools(user_message)

            # Save the conversation to the database
            ConversationHistory.objects.create(  # type: ignore
                user_message=user_message,
                assistant_response=llm_response
            )

            return Response(
                {
                    "success": True,
                    "data": {
                        "response": llm_response,
                    }
                },
                status=status.HTTP_200_OK,
            )
        except Exception:
            return Response(
                {
                    "success": False,
                    "error": {
                        "code": "INTERNAL_ERROR",
                        "message": "An internal server error occurred",
                        "details": "Please try again later"
                    }
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )
