from django.contrib import admin
from django.utils.html import format_html
from django.utils.safestring import mark_safe
from .models import Citizen, VerificationLog

@admin.register(Citizen)
class CitizenAdmin(admin.ModelAdmin):
    # Professional list view with photo thumbnails
    list_display = ('display_photo', 'nin', 'full_name', 'dob', 'status_badge')
    list_filter = ('is_active', 'dob')
    search_fields = ('nin', 'first_name', 'last_name')
    readonly_fields = ('display_photo_large',)
    
    def full_name(self, obj):
        return f"{obj.first_name} {obj.last_name}"
    
    def display_photo(self, obj):
        if obj.photo:
            return format_html('<img src="{}" style="width: 45px; height: 45px; border-radius: 50%; border: 2px solid #198754;" />', obj.photo.url)
        return mark_safe('<div style="width: 45px; height: 45px; border-radius: 50%; background: #eee; display: inline-block;"></div>')
    display_photo.short_description = 'Photo'

    def status_badge(self, obj):
        if obj.is_active:
            return mark_safe('<span style="padding: 5px 10px; border-radius: 20px; background: #d1fae5; color: #065f46; font-weight: bold; font-size: 10px;">ACTIVE</span>')
        return mark_safe('<span style="padding: 5px 10px; border-radius: 20px; background: #fee2e2; color: #991b1b; font-weight: bold; font-size: 10px;">INACTIVE</span>')
    status_badge.short_description = 'Status'

    def display_photo_large(self, obj):
        """Readonly large photo for the change-view page."""
        if obj.photo:
            return format_html(
                '<img src="{}" style="max-width: 320px; height: auto; border-radius: 8px; border: 2px solid #e6e6e6;" />',
                obj.photo.url,
            )
        return "No photo"
    display_photo_large.short_description = 'Photo'

@admin.register(VerificationLog)
class LogAdmin(admin.ModelAdmin):
    list_display = ('timestamp', 'colored_verifier', 'nin_queried', 'ip_address')
    list_filter = ('timestamp', 'verifier')
    readonly_fields = ('verifier', 'nin_queried', 'timestamp', 'ip_address')

    def colored_verifier(self, obj):
        return format_html('<strong style="color: #1e73be;">{}</strong>', obj.verifier.username)
    colored_verifier.short_description = 'Authorized Verifier'
    class Media:
        css = {
            'all': ('admin/css/base.css',)
        }


# Attach admin CSS to citizen admin as well
CitizenAdmin.Media = type('Media', (), {'css': {'all': ('admin/css/base.css',)}})