
# Hotel Reservas - Proyecto entregable

Contenido:
- app/: aplicación Flask
- data/dataset_defectos.csv: 500 registros simulados
- metrics/: sistema_metricas.py
- scripts/: scripts para poblar DB, simular 5 días, generar PPTX
- tests/: pytest tests
- Matriz_Riesgo_RPN.xlsx
- docs/Plan_Pruebas_Hotel.md

## Cómo usar (resumen)
1. Crear y activar entorno virtual:
   python -m venv .venv
   .venv\\Scripts\\activate   (Windows)  ó  source .venv/bin/activate  (Mac/Linux)

2. Instalar dependencias:
   pip install -r requirements.txt

3. Poblar DB:
   python scripts/populate_db.py

4. Ejecutar app:
   python -m app.app

5. Ejecutar tests:
   pytest --html=outputs/report.html

6. Simular 5 días y generar dashboards:
   python scripts/simulate_days.py
   python scripts/generate_dashboards.py
   python scripts/generate_pptx.py

