from django.db import models


class ConversationHistory(models.Model):
    """
    Model to store the history of conversations between users and the assistant.
    """
    user_message = models.TextField(help_text="The message sent by the user")
    assistant_response = models.TextField(
        help_text="The response from the assistant")
    timestamp = models.DateTimeField(
        auto_now_add=True, help_text="When the conversation occurred")

    class Meta:
        verbose_name = "Conversation History"
        ordering = ['-timestamp']

    def __str__(self):
        return f"Conversation at {self.timestamp}"
