from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Lead
from .scraper import scrape_ecommerce, scrape_google_maps

# Create your views here.

class LeadScraperAPI(APIView):
    def get(self, request):
        source = request.GET.get('source')
        query = request.GET.get('query')
        url = request.GET.get('url')
        

        if source == "googlemaps":
            data = scrape_google_maps(query)

        else :
            return Response({'error': 'Invalid source'}, status=400)
        
        for d in data:
            Lead.objects.create(**d)

        return Response(data)