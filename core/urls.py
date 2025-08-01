from django.urls import path
from .views import *
urlpatterns = [
    path('', home, name='home'),
    path('courses/', courses, name='courses'),
    path('about/', about, name='about'),
    path('login/', login, name='login'),
]
#ب