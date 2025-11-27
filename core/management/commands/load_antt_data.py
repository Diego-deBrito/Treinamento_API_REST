import csv
import os
from datetime import datetime
from django.conf import settings
from django.core.management.base import BaseCommand
from core.models import ServerReport

class Command(BaseCommand):
    help = 'Carrega dados do arquivo CSV da ANTT'

    def add_arguments(self, parser):
        parser.add_argument('csv_file', type=str, help='Caminho para o arquivo CSV')

    def handle(self, *args, **kwargs):
        csv_file_path = kwargs['csv_file']
        
        if not os.path.exists(csv_file_path):
            self.stdout.write(self.style.ERROR('Arquivo não encontrado!'))
            return

        # Mapeamento de meses PT-BR para números
        month_map = {
            'jan': '01', 'fev': '02', 'mar': '03', 'abr': '04', 'mai': '05', 'jun': '06',
            'jul': '07', 'ago': '08', 'set': '09', 'out': '10', 'nov': '11', 'dez': '12'
        }

        records_to_create = []

        with open(csv_file_path, 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            
            for row in reader:
                try:
                    # 1. Tratamento da Data (Ex: 01.jan.2024)
                    raw_date = row['Date'].lower()
                    day, month_str, year = raw_date.split('.')
                    month_num = month_map.get(month_str, '01')
                    formatted_date = f"{year}-{month_num}-{day}"

                    # 2. Tratamento de Números (Lida com vazios e converte para int/float)
                    def clean_int(val):
                        return int(val) if val and val.strip() else 0
                    
                    def clean_float(val):
                        if val and val.strip():
                            return float(val.replace(',', '.')) # Troca vírgula por ponto se necessário
                        return 0.0

                    # 3. Criação do Objeto (Mas não salva ainda)
                    report = ServerReport(
                        date=formatted_date,
                        file_server=row['File Server'],
                        no_of_folders=clean_int(row.get('No of Folders')),
                        no_of_files=clean_int(row.get('No of Files')),
                        size_gb=clean_float(row.get('Size of all Files and Folders GB')),
                        
                        files_shared_publicly=clean_int(row.get('Files Shared Publicly Including Inherited')),
                        files_shared_external=clean_int(row.get('Files Shared With External Users Including Inherited')),
                        folders_broken_permissions=clean_int(row.get('No of Folders with Broken Permissions')),
                        
                        collaboration_links=clean_int(row.get('Collaboration Links'))
                    )
                    records_to_create.append(report)

                except Exception as e:
                    self.stdout.write(self.style.WARNING(f"Erro na linha {row.get('File Server')}: {e}"))

        # Bulk Create para performance (Salva tudo de uma vez)
        ServerReport.objects.bulk_create(records_to_create)
        self.stdout.write(self.style.SUCCESS(f'Sucesso! {len(records_to_create)} registros importados.'))