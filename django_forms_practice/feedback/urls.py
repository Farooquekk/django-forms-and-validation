from django.urls import path
from .views import contact_view,feedback_view

urlpatterns = [
    path('contact/',contact_view,name='contact'),
    path('feedback/',feedback_view,name='feedback'),
]
