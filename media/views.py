from django.shortcuts import render, redirect
from django.http import HttpResponse, JsonResponse
from django.views.decorators.http import require_http_methods
from django.contrib.auth.decorators import login_required, user_passes_test
import zipfile
import os
from io import BytesIO

# Create your views here.
from .models import Photo, Video, Document

def is_admin(user):
    """Check if user is admin"""
    return user.is_staff or user.is_superuser

@login_required(login_url='admin:login')
@user_passes_test(is_admin)
def admin_upload(request):
    """Admin interface for uploading multiple files"""
    if request.method == 'POST':
        uploaded_count = 0
        errors = []
        
        # Handle photo uploads
        photos = request.FILES.getlist('photos')
        for photo in photos:
            try:
                Photo.objects.create(
                    title=photo.name.rsplit('.', 1)[0],
                    image=photo,
                    is_active=True
                )
                uploaded_count += 1
            except Exception as e:
                errors.append(f"Photo {photo.name}: {str(e)}")
        
        # Handle video uploads
        videos = request.FILES.getlist('videos')
        for video in videos:
            try:
                Video.objects.create(
                    title=video.name.rsplit('.', 1)[0],
                    file=video,
                    is_active=True
                )
                uploaded_count += 1
            except Exception as e:
                errors.append(f"Video {video.name}: {str(e)}")
        
        # Handle document uploads
        documents = request.FILES.getlist('documents')
        for document in documents:
            try:
                Document.objects.create(
                    title=document.name.rsplit('.', 1)[0],
                    file=document,
                    is_active=True
                )
                uploaded_count += 1
            except Exception as e:
                errors.append(f"Document {document.name}: {str(e)}")
        
        return JsonResponse({
            'status': 'success' if not errors else 'partial',
            'uploaded': uploaded_count,
            'errors': errors
        })
    
    return render(request, 'media/admin_upload.html')

@require_http_methods(["POST"])
def bulk_download(request):
    """Download multiple files as ZIP"""
    photo_ids = request.POST.getlist('photo_ids')
    video_ids = request.POST.getlist('video_ids')
    document_ids = request.POST.getlist('document_ids')
    
    if not photo_ids and not video_ids and not document_ids:
        return HttpResponse('No files selected', status=400)
    
    # Create ZIP file in memory
    zip_buffer = BytesIO()
    with zipfile.ZipFile(zip_buffer, 'w', zipfile.ZIP_DEFLATED) as zip_file:
        # Add photos
        for photo_id in photo_ids:
            try:
                photo = Photo.objects.get(id=photo_id, is_active=True)
                if photo.image:
                    file_path = photo.image.path
                    arcname = f"photos/{photo.title}_{photo.id}.jpg"
                    zip_file.write(file_path, arcname=arcname)
            except Photo.DoesNotExist:
                pass
        
        # Add videos
        for video_id in video_ids:
            try:
                video = Video.objects.get(id=video_id, is_active=True)
                if video.file:
                    file_path = video.file.path
                    arcname = f"videos/{video.title}_{video.id}.mp4"
                    zip_file.write(file_path, arcname=arcname)
            except Video.DoesNotExist:
                pass
        
        # Add documents
        for document_id in document_ids:
            try:
                document = Document.objects.get(id=document_id, is_active=True)
                if document.file:
                    file_path = document.file.path
                    ext = os.path.splitext(document.file.name)[1]
                    arcname = f"documents/{document.title}_{document.id}{ext}"
                    zip_file.write(file_path, arcname=arcname)
            except Document.DoesNotExist:
                pass
    
    zip_buffer.seek(0)
    response = HttpResponse(zip_buffer.getvalue(), content_type='application/zip')
    response['Content-Disposition'] = 'attachment; filename="mediahub_files.zip"'
    return response

def user_media_view(request):
    """User interface showing all media for viewing and downloading"""
    photos = Photo.objects.filter(is_active=True).order_by('-uploaded_at')
    videos = Video.objects.filter(is_active=True).order_by('-uploaded_at')
    documents = Document.objects.filter(is_active=True).order_by('-uploaded_at')
    
    context = {
        'photos': photos,
        'videos': videos,
        'documents': documents,
        'page_title': "Media Library",
        'show_bulk_download': False,
        'is_user_view': True
    }
    
    return render(request, 'media/user_view.html', context)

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

def get_all_media(request):
    """Get all media for bulk operations"""
    photos = Photo.objects.filter(is_active=True).order_by('-uploaded_at')
    videos = Video.objects.filter(is_active=True).order_by('-uploaded_at')
    documents = Document.objects.filter(is_active=True).order_by('-uploaded_at')
    
    context = {
        'photos': photos,
        'videos': videos,
        'documents': documents,
        'page_title': "All Media",
        'show_bulk_download': True
    }
    
    return render(request, 'media/today.html', context)