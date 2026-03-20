from django.test import TestCase
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from unittest.mock import patch

class SmartLOFTests(APITestCase):

    @patch('smart_api.services.LOFIntegrationService.get_reactor_context')
    def test_get_status_success(self, mock_get):
        """
        Test that the API returns success when provided with mock data.
        Requirement VII: Automated Testing
        """
        # We tell the mock what to return instead of calling the real API
        mock_get.return_value = {
            "system_name": "Smart LOF Reactor",
            "team": "Roa, Acibron, Siglos, Cordova",
            "fermentation_analysis": {"status": "Optimal"}
        }

        url = reverse('lof-status')
        response = self.client.get(url, {'city': 'Malaybalay'})
        
        # Now this will compare 200 == 200
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['system_name'], "Smart LOF Reactor")