from django.urls import path
from . import views

urlpatterns = [
    # User Interface
    path('', views.user_media_view, name='user_media'),  # Main user view - see all media
    path('media/', views.user_media_view, name='media_view'),  # Alternative media view route
    
    # Admin Interface
    path('admin/upload/', views.admin_upload, name='admin_upload'),  # Admin upload page
    
    # Bulk download
    path('bulk-download/', views.bulk_download, name='bulk_download'),  # Bulk download as ZIP
    
    # Legacy routes (keeping for compatibility)
    path('photos/', views.today_photos, name='today_photos'),
    path('videos/', views.today_videos, name='today_videos'),
    path('files/', views.today_files, name='today_files'),
    path('home/', views.home, name='home'),
]