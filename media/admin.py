# media/admin.py
from django.contrib import admin
from .models import Photo, Video, Document

# Register your models here.
admin.site.register(Photo)
admin.site.register(Video)
admin.site.register(Document)