from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .llm import get_llm_response


class ChatAPIView(APIView):
    def post(self, request):
        """
        POST request to the chat API.
        Args:
            request: The request object containing the message to be sent.
        Returns:
            Response: The response object containing the message received.
            If the message is blank, it returns an error.
            If the message is not blank, it returns a response using the LLM.
        """

        user_message = request.data.get('message')

        if not user_message:
            return Response(
                {"error": "Blank message provided"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        try:
            system_prompt = "You are a helpful AI assistant. Provide clear, concise, and helpful responses to user queries."
            llm_response = get_llm_response(system_prompt, user_message)

            return Response(
                {
                    "success": True,
                    "data": {
                        "response": llm_response
                    }
                },
                status=status.HTTP_200_OK,
            )
        except Exception as e:
            return Response(
                {
                    "success": False,
                    "error": f"Failed to get LLM response: {str(e)}"
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )
