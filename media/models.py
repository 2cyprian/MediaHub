# media/models.py
from django.db import models

class Media(models.Model):
    title = models.CharField(max_length=255, blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        abstract = True

    def __str__(self):
        return f"{self.title or self._default_name()} ({self.uploaded_at.strftime('%Y-%m-%d')})"

    def _default_name(self):
        return "Media"


class Photo(Media):
    image = models.ImageField(upload_to='uploads/photos/')

    def _default_name(self):
        return "Photo"


class Video(Media):
    file = models.FileField(upload_to='uploads/videos/')

    def _default_name(self):
        return "Video"


class Document(Media):
    file = models.FileField(upload_to='uploads/documents/')

    def _default_name(self):
        return "Document"
    
class Files(Media):
    file = models.FileField(upload_to='uploads/files/')

    def _default_name(self):
        return "File"