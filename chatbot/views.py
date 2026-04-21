from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Location

@api_view(['POST'])
def store_location(request):
    lat = request.data.get('latitude')
    lon = request.data.get('longitude')

    if lat is None or lon is None:
        return Response({'error': 'latitude and longitude are required'}, status=status.HTTP_400_BAD_REQUEST)

    Location.objects.create(latitude=lat, longitude=lon)
    return Response({'status': 'saved'}, status=status.HTTP_201_CREATED)

@api_view(['GET'])
def show_locations(request):
    locations = Location.objects.all().order_by('-date')
    data = [
        {'date': loc.date, 'latitude': loc.latitude, 'longitude': loc.longitude}
        for loc in locations
    ]
    return Response(data)
