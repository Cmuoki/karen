from django.contrib import admin
from .models import SessionBooking, ContactMessage  # Import ContactMessage

@admin.register(SessionBooking)
class SessionBookingAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'session_date', 'submitted_at')
    search_fields = ('name', 'email', 'phone')
    list_filter = ('session_date', 'submitted_at')

@admin.register(ContactMessage)  # Register ContactMessage here
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'submitted_at')
    search_fields = ('name', 'email', 'subject')
    list_filter = ('submitted_at',)
