from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),                  # landing page
    path('references/', views.view_references, name='view_references'),  # list of references
    path('add/', views.add_reference, name='add_reference'),
    path('update/<int:pk>/', views.update_reference, name='update_reference'),
    path('delete/<int:pk>/', views.delete_reference, name='delete_reference'),
]
