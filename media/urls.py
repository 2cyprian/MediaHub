from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),  # Homepage showing all media
    path('photos/', views.today_photos, name='today_photos'),
    path('videos/', views.today_videos, name='today_videos'),
    path('files/', views.today_files, name='today_files'),
]