from .views import *
from django.urls import path

urlpatterns = [
    path('', posts_list),
]
