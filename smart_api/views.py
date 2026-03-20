from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .services import LOFIntegrationService

class SmartLOFStatusView(APIView):
    def get(self, request):
        # Requirement IV: Error Handling (Missing query param)
        city = request.query_params.get('city', 'Malaybalay')
        
        data = LOFIntegrationService.get_reactor_context(city)
        
        if "error" in data:
            return Response(data, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
            
        return Response(data, status=status.HTTP_200_OK)