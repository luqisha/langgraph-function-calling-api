from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status


class ChatAPIView(APIView):
    def post(self, request):
        """
        POST request to the chat API.
        Args:
            request: The request object containing the message to be sent.
        Returns:
            Response: The response object containing the message received.
            If the message is blank, it returns an error.
            If the message is not blank, it returns a response.
        """

        user_message = request.data.get('message')

        if not user_message:
            return Response(
                {"error": "Blank message provided"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        message_response = f"You said: {user_message}"

        return Response(
            {"response": message_response},
            status=status.HTTP_200_OK,
        )
