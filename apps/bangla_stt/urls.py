from django.urls import path
from apps.bangla_stt.views import index
urlpatterns = [
    path('', index, name='index'),
]