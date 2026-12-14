from django.conf import settings
from django.db import models

class Application(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('reviewed', 'Reviewed'),
        ('rejected', 'Rejected'),
        ('shortlisted', 'Shortlisted'),
        ('accepted', 'Accepted'),
    ]

    candidate = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='applications',
    )
    
    job = models.ForeignKey(
        'jobs.Job',
        on_delete=models.CASCADE,
        related_name='applications',
    )
    
    resume = models.ForeignKey(
        'resumes.Resume',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
    )
    
    cover_letter = models.TextField(blank=True)
    
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending',
    )
    
    applied_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'web_applications'
        constraints = [
            models.UniqueConstraint(
                fields=['candidate', 'job'],
                name='unique_application'
            )
        ]
    
    def __str__(self):
        return f"{self.candidate} - {self.job}"