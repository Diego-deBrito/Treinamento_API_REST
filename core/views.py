from rest_framework import viewsets, views, response
from django.db.models import Sum
from .models import ServerReport
from .serializers import ServerReportSerializer
from django.views.generic import TemplateView




class DashboardView(TemplateView):
    template_name = "dashboard.html"


class ServerReportViewSet(viewsets.ModelViewSet):
    """
    CRUD completo para os relatórios de servidor.
    Suporta filtros por data e nome do servidor.
    """
    queryset = ServerReport.objects.all()
    serializer_class = ServerReportSerializer
    filterset_fields = ['date', 'file_server']

class DashboardMetricsView(views.APIView):
    """
    Endpoint otimizado para gráficos do Frontend.
    Retorna a evolução do armazenamento e riscos agrupados por data.
    """
    def get(self, request):
        # Agrupa por data para o gráfico de linha
        data = ServerReport.objects.values('date').annotate(
            total_size_gb=Sum('size_gb'),
            total_files=Sum('no_of_files'),
            total_public_files=Sum('files_shared_publicly')
        ).order_by('date')
        
        return response.Response(data)