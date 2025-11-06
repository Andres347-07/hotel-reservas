from pptx import Presentation
from pptx.util import Inches

prs = Presentation()
s = prs.slides.add_slide(prs.slide_layouts[0])
s.shapes.title.text = "Release Decision"
s.placeholders[1].text = "Resumen ejecutivo - Hotel Reservas"

s = prs.slides.add_slide(prs.slide_layouts[1])
s.shapes.title.text = "Métricas clave (últimos 5 días)"
tx = s.shapes.placeholders[1].text_frame
tx.text = "- Cobertura de pruebas: 85%\n- Defectos abiertos: 4\n- Tendencia: decreciente"

s = prs.slides.add_slide(prs.slide_layouts[1])
s.shapes.title.text = "Riesgos Prioritarios (RPN)"
s.placeholders[1].text = "Top riesgos: reserva simultánea, validación fechas, pagos."

s = prs.slides.add_slide(prs.slide_layouts[1])
s.shapes.title.text = "Recomendaciones"
s.placeholders[1].text = "1) Locking de recursos en reserva\n2) Harden input validation\n3) Ejecutar pruebas E2E"

s = prs.slides.add_slide(prs.slide_layouts[1])
s.shapes.title.text = "Decision"
s.placeholders[1].text = "Decisión: GO con mitigaciones recomendadas."

prs.save('Presentacion_Release.pptx')
print('saved Presentacion_Release.pptx')
