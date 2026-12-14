from django.urls import path
from . import views

urlpatterns = [
    path('', views.blog_list, name='blog_list'),
    path('delete-selected/', views.delete_selected_students, name='delete_selected_students'),
]