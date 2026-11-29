from django.db import models
from django.utils import timezone

class CaseReport(models.Model):
    THREAT_CHOICES = [
        ('low', 'Low — Bullying / Harassment'),
        ('medium', 'Medium — Corruption / Cover-up'),
        ('high', 'High — Violence / Organized Crime'),
        ('critical', 'Critical — Immediate Danger'),
    ]

    STATUS_CHOICES = [
        ('new', 'New'),
        ('in_progress', 'In Progress'),
        ('resolved', 'Resolved'),
        ('dismissed', 'Dismissed'),
    ]

    reporter_name = models.CharField(max_length=120)
    school_name = models.CharField(max_length=200)
    threat_level = models.CharField(max_length=20, choices=THREAT_CHOICES)
    contact_email = models.EmailField(blank=True)
    details = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')
    created_at = models.DateTimeField(default=timezone.now)
    reviewed_at = models.DateTimeField(null=True, blank=True)
    admin_notes = models.TextField(blank=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"[{self.get_threat_level_display()}] {self.school_name} — {self.reporter_name}"