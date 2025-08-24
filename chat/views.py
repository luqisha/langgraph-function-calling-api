from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .agents import run_agent_with_tools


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
                {"error": "Blank message provided"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        try:
            # Use the LangGraph agent with function calling
            llm_response = run_agent_with_tools(user_message)

            return Response(
                {
                    "success": True,
                    "data": {
                        "response": llm_response
                    }
                },
                status=status.HTTP_200_OK,
            )
        except Exception:
            return Response(
                {
                    "success": False,
                    "error": {
                        "type": status.HTTP_500_INTERNAL_SERVER_ERROR,
                        "message": "Internal Server Error"
                    }
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )
