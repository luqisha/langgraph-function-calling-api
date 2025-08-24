from django.contrib import admin
from .models import ConversationHistory


@admin.register(ConversationHistory)
class ConversationHistoryAdmin(admin.ModelAdmin):
    """
    Admin class for the ConversationHistory model.
    """
    list_display = ('timestamp_display', 'user_message_preview',
                    'assistant_response_preview')
    list_filter = ('timestamp',)
    search_fields = ('user_message', 'assistant_response')
    readonly_fields = ('timestamp', 'user_message', 'assistant_response')

    def timestamp_display(self, obj):
        """Display timestamp with full precision"""
        if obj.timestamp:
            return obj.timestamp.strftime('%Y-%m-%d %H:%M:%S')
        return '-'
    timestamp_display.short_description = 'Timestamp'
    timestamp_display.admin_order_field = 'timestamp'

    def user_message_preview(self, obj):
        """Show a preview of the user message (first 50 characters)"""
        if len(obj.user_message) > 50:
            return obj.user_message[:50] + '...'
        else:
            return obj.user_message
    user_message_preview.short_description = 'User Message'

    def assistant_response_preview(self, obj):
        """Show a preview of the assistant response (first 50 characters)"""
        if len(obj.assistant_response) > 50:
            return obj.assistant_response[:50] + '...'
        else:
            return obj.assistant_response
    assistant_response_preview.short_description = 'Assistant Response'
