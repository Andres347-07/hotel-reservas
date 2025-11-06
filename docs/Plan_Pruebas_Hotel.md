
# Plan de Pruebas - Hotel Reservas (IEEE 829)

## 1. Test Plan Identifier
TP-HOTEL-001

## 2. Introduction
Documento que define el plan de pruebas para la aplicación Hotel Reservas.

## 3. Test Items
Modules: auth, search, booking, payment, db, api, reports

## 4. Features to be tested
1. Registro de usuarios
2. Login/logout
3. Búsqueda por fechas y tipo
4. Validación de disponibilidad
5. Reserva de habitación
6. Pago simulado
7. Anulación de reserva
8. Gestión de perfil usuario
9. Integridad de datos
10. Manejo de entradas inválidas

## 5. Features not to be tested
Integraciones externas reales de pago.

## 6. Approach
Pruebas unitarias y de integración con pytest; pruebas manuales E2E.

## 7. Pass/Fail criteria
Se definen criterios de salida en la sección 8 del entregable.

## 8. Suspension criteria
Si >20% tests fallan en una ejecución, suspender y analizar.

## 9. Test deliverables
- Reporte pytest HTML
- Dashboards snapshots
- Matriz RPN
- Presentación ejecutiva

## 10. Testing tasks
Ver cronograma en docs/schedule (no incluido).

## 11. Environmental needs
Python 3.8+, SQLite, VS Code.

## 12. Responsibilities
Equipo QA: ejecución y reportes.

## 13. Staffing and training
1 QA lead, 1 dev.

## 14. Schedule
Simulación 5 días de pruebas.

## 15. Risks and contingencies
Ver Matriz_Riesgo_RPN.xlsx

## 16. Approvals
QA Lead / Product Owner
