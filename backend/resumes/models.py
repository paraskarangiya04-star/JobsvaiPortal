from django.conf import settings
from django.db import models

class Resume(models.Model):
    candidate = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='resumes',
    )
    
    title = models.CharField(max_length=200)
    file = models.FileField(upload_to='resumes/')
    skills = models.TextField(blank=True)
    experience_years = models.IntegerField(null=True, blank=True)
    
    cerated_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'web_resumes'
        
    def __str__(self):
        return self.title
    
