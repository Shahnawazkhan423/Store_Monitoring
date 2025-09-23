from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.http import JsonResponse
from .helper import generate_data
from .models import StoreModel, StoreStatusModel, StoreReport
import random
class TriggerReportView(APIView):
    def post(self, request, store_id):
        try:
            store = StoreModel.objects.get(store_id=store_id)
        except StoreModel.DoesNotExist:
            return JsonResponse({"error": "Store not found."}, status=404)

        while True:
            report_id = random.randint(10**15, 10**16 - 1) 
            if not StoreReport.objects.filter(report_id=report_id).exists():
                break

        report = StoreReport.objects.create(report_id=report_id,status=0,store=store)

        generate_data(report)

        return Response({"report_id": str(report_id)}, status=status.HTTP_202_ACCEPTED)

class GetReportView(APIView):
    def get(self, request, report_id):
        try:
            report = StoreReport.objects.get(report_id=report_id)
        except StoreReport.DoesNotExist:
            return JsonResponse({"error": "Report not found."}, status=404)

        if report.status == 0: 
            return JsonResponse({"status": "Running"})
        
        return JsonResponse({
            "status": "Complete",
            "report_url": report.report_url.url if report.report_url else None
        })


