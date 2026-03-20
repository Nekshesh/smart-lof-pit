from django.urls import path
from .views import SmartLOFStatusView

urlpatterns = [
    # Full URL: /api/v1/status/?city=Malaybalay
    path('status/', SmartLOFStatusView.as_view(), name='lof-status'),
]