from django.urls import path
from .views import LeadScraperAPI

urlpatterns = [
    path("scrape/", LeadScraperAPI.as_view()),
]