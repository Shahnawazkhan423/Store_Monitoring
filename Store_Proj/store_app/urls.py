from django.urls import path
from .views import TriggerReportView, GetReportView

urlpatterns = [
    path('trigger_report/<uuid:store_id>/', TriggerReportView.as_view(), name='trigger-report'),
    path('get_report/<int:report_id>/', GetReportView.as_view(), name='get-report'),
]