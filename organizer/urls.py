from django.urls import path

from . import views

urlpatterns = [
    path('organize', views.organize, name='organize'),
    path('results', views.results, name='results'),
    path('api/uploads', views.list_uploads, name='list_uploads'),
]
