from django.contrib import admin
from django.urls import path, include

from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(['GET', 'POST', 'PUT', 'DELETE'])
def hello(request):

    
    if request.method == 'GET':
        return Response({
            "message": "Hello 5B",
            "method": "Fue por el GET"
        })

    if request.method == 'POST':
        return Response({
            "message": "Hello 5B",
            "method": "Fue por el POST"
        })    

    if request.method == 'PUT':
        return Response({
            "message": "Hello 5B",
            "method": "Fue por el PUT"
        })

    if request.method == 'DELETE':
        return Response({
            "message": "Hello 5B",
            "method": "Fue por el DELETE"
        })

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', hello),
    path('api/cars/', include('cars.urls'))
]
