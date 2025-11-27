from django.db import models

class ServerReport(models.Model):
    # Identificadores Principais
    date = models.DateField(help_text="Data do relatório")
    file_server = models.CharField(max_length=255, help_text="Nome do Servidor")
    
    # Métricas de Volume
    no_of_folders = models.BigIntegerField(default=0)
    no_of_files = models.BigIntegerField(default=0)
    size_gb = models.DecimalField(max_digits=15, decimal_places=2, help_text="Size of all Files and Folders GB")
    
    # Métricas de Segurança/Risco
    files_shared_publicly = models.IntegerField(default=0, help_text="Files Shared Publicly Including Inherited")
    files_shared_external = models.IntegerField(default=0, help_text="Files Shared With External Users")
    folders_broken_permissions = models.IntegerField(default=0)
    
    # Métricas de Colaboração
    collaboration_links = models.IntegerField(default=0)
    
    # Timestamp de importação
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date']
        indexes = [
            models.Index(fields=['date', 'file_server']),
        ]

    def __str__(self):
        return f"{self.file_server} - {self.date}"