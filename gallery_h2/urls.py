
from django.urls import path
from gallery_app_h2 import views

urlpatterns = [
    path('', views.gallery_view, name='gallery'),
    path('contact/', views.contact_view, name='contact'),
]
