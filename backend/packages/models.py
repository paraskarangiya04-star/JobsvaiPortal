from django.conf import settings
from django.db import models

class Package(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )
    
    duration_days = models.PositiveIntegerField()
    job_post_limit = models.PositiveIntegerField()
    
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
    )
    
    is_active = models.BooleanField(default=True)
    crated_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'web_packages'
    
    def __str__(self):
        return self.name
    
