from django.contrib import admin
from django.utils import timezone
from .models import CaseReport

@admin.register(CaseReport)
class CaseReportAdmin(admin.ModelAdmin):
    list_display = ('school_name', 'threat_level', 'status', 'reporter_name', 'created_at')
    list_filter = ('status', 'threat_level', 'created_at')
    search_fields = ('school_name', 'reporter_name', 'details')
    readonly_fields = ('created_at', 'reviewed_at')
    list_editable = ('status',)  # change status directly from the list!

    fieldsets = (
        ('Report Info', {
            'fields': ('reporter_name', 'school_name', 'threat_level', 'contact_email')
        }),
        ('Details', {
            'fields': ('details',)
        }),
        ('ERPB Handling', {
            'fields': ('status', 'admin_notes', 'created_at', 'reviewed_at')
        }),
    )

    actions = ['mark_in_progress', 'mark_resolved']

    @admin.action(description='Mark selected reports as In Progress')
    def mark_in_progress(self, request, queryset):
        queryset.update(status='in_progress', reviewed_at=timezone.now())

    @admin.action(description='Mark selected reports as Resolved')
    def mark_resolved(self, request, queryset):
        queryset.update(status='resolved', reviewed_at=timezone.now())