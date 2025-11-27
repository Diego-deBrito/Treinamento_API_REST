from rest_framework import serializers
from .models import ServerReport

class ServerReportSerializer(serializers.ModelSerializer):
    class Meta:
        model = ServerReport
        fields = '__all__'

class DashboardStatsSerializer(serializers.Serializer):
    """Serializer para os dados agregados do dashboard"""
    date = serializers.DateField()
    total_size_gb = serializers.DecimalField(max_digits=20, decimal_places=2)
    total_files = serializers.IntegerField()
    total_risks = serializers.IntegerField()