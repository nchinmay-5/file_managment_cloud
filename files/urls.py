from django.urls import path
from . import views
app_name = 'files'
urlpatterns = [
    path('home/',views.dashboard,name='dashboard'),
]