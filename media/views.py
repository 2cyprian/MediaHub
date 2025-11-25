from django.shortcuts import render

# Create your views here.
from .models import Photo, Video, Document

def home(request):
    """Homepage view showing all media types"""
    # Get all active media, ordered by upload date (newest first)
    photos = Photo.objects.filter(is_active=True).order_by('-uploaded_at')[:6]  # Limit to 6 for homepage
    videos = Video.objects.filter(is_active=True).order_by('-uploaded_at')[:6]
    documents = Document.objects.filter(is_active=True).order_by('-uploaded_at')[:6]
    
    context = {
        'photos': photos,
        'videos': videos,
        'documents': documents,
        'page_title': "Today's Media Hub"
    }
    
    return render(request, 'media/today.html', context)

def today_photos(request):
    # 1. Retrieve all active photos from the database, ordered by upload date (newest first)
    photos = Photo.objects.filter(is_active=True).order_by('-uploaded_at')
    
    # 2. Package the data to be sent to the template
    context = {
        'photos': photos,
        'videos': [],  # Empty for photos-only view
        'documents': [],  # Empty for photos-only view
        'page_title': "Today's Photo Delivery"
    }
    
    # 3. Render the template
    return render(request, 'media/today.html', context)
def today_videos(request):
    # 1. Retrieve all active videos from the database, ordered by upload date (newest first)
    videos = Video.objects.filter(is_active=True).order_by('-uploaded_at')
    
    # 2. Package the data to be sent to the template
    context = {
        'photos': [],  # Empty for videos-only view
        'videos': videos,
        'documents': [],  # Empty for videos-only view
        'page_title': "Today's Video Delivery"
    }
    
    # 3. Render the template
    return render(request, 'media/today.html', context)

def today_files(request):
    # 1. Retrieve all active documents from the database, ordered by upload date (newest first)
    documents = Document.objects.filter(is_active=True).order_by('-uploaded_at')
    
    # 2. Package the data to be sent to the template
    context = {
        'photos': [],  # Empty for documents-only view
        'videos': [],  # Empty for documents-only view
        'documents': documents,
        'page_title': "Today's File Delivery"
    }
    
    # 3. Render the template
    return render(request, 'media/today.html', context)