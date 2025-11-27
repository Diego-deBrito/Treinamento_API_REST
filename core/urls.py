# core/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ServerReportViewSet, DashboardMetricsView
from .views import ServerReportViewSet, DashboardMetricsView, DashboardView


# O Router cria automaticamente as rotas para o ViewSet (GET, POST, PUT, DELETE)
router = DefaultRouter()
router.register(r'reports', ServerReportViewSet, basename='server-report')

urlpatterns = [
    # Inclui as rotas geradas pelo router (ex: /reports/)
    path('', include(router.urls)),
    
    # Rota específica manual para o gráfico do dashboard
    path('dashboard/metrics/', DashboardMetricsView.as_view(), name='dashboard-metrics'),
    path('dashboard/', DashboardView.as_view(), name='dashboard-ui'),
]