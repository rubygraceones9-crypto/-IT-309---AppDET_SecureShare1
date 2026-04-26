from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class SharedFile(models.Model):
    CATEGORY_CHOICES = [
        ('DOC', 'Document'),
        ('IMG', 'Image'),
        ('VID', 'Video'),
        ('APP', 'Application'),
        ('OTH', 'Other'),
    ]

    file = models.FileField(upload_to='shared_files/')
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    uploader = models.ForeignKey(User, on_delete=models.CASCADE, related_name='uploaded_files')
    upload_date = models.DateTimeField(default=timezone.now)
    expires_at = models.DateTimeField(null=True, blank=True)
    is_public = models.BooleanField(default=False)
    shared_with = models.ManyToManyField(User, related_name='shared_files', blank=True)
    
    # New unique fields
    category = models.CharField(max_length=3, choices=CATEGORY_CHOICES, default='OTH')
    file_size = models.BigIntegerField(default=0) # Size in bytes
    download_count = models.PositiveIntegerField(default=0)
    
    def formatted_size(self):
        size = self.file_size
        for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
            if size < 1024.0:
                return f"{size:.1f} {unit}"
            size /= 1024.0
        return f"{size:.1f} PB"

    def __str__(self):
        return self.title

    def is_expired(self):
        if self.expires_at:
            return timezone.now() > self.expires_at
        return False

    class Meta:
        ordering = ['-upload_date']
