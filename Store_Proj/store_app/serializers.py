from rest_framework import serializers
from .models import ReportStatus

class ReportStatusSerializer(serializers.ModelSerializer):
    class Meta:
        models = ReportStatus
        fields = '__all__'