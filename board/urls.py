from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('post/', views.post_message, name='post_message'),
    path('message/<int:pk>/', views.message_detail, name='message_detail'),
    path('message/<int:pk>/like/', views.like_message, name='like_message'),
]
