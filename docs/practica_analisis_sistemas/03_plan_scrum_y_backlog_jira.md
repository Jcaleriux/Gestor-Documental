# Plan Scrum Y Backlog Para Jira

## Configuración General

- Proyecto Jira existente: `SCRUM`
- Nombre aprobado: `SendaDocs`
- Equipo: José Antonio Ramírez Calero y José Sosa
- Fecha límite: 4 de agosto de 2026 a las 18:00
- Fecha interna de cierre: 3 de agosto de 2026
- Método de estimación: Story Points con escala Fibonacci `1, 2, 3, 5, 8`

El módulo futuro de cotizaciones y el posible acceso de usuarios externos quedan excluidos del backlog de la práctica.

## Registro De Jira

- `SCRUM-1`: Proyecto - Análisis de sistemas.
- `SCRUM-2`: Consolidación de análisis documental en el Dashboard.
- `SCRUM-3` a `SCRUM-18`: 16 actividades importadas y vinculadas con sus épicas.
- Nombre visible del espacio actualizado a `SendaDocs`.
- Sprint 1 activo del 24 al 28 de julio con 9 actividades y 37 Story Points.
- Sprint 2 planificado del 29 de julio al 2 de agosto con 7 actividades y 37 Story Points.
- Archivo fuente de la importación: `jira_backlog_import.csv`.
- José Sosa ya tiene acceso al proyecto.
- Las actividades cuya descripción identifica a José Antonio se encuentran asignadas a su cuenta; las tareas de José Sosa se mantienen separadas y no se atribuyen a José Antonio.

## Roles Scrum

### José Antonio Ramírez Calero

- propietario intelectual exclusivo de SendaDocs;
- Product Owner;
- líder técnico;
- desarrollador principal;
- responsable de alcance, arquitectura, implementación y validación funcional.

### José Sosa

- Scrum Master académico;
- apoyo en análisis;
- revisión de requisitos y diagramas;
- revisión de evidencias de prueba;
- apoyo en presentación, ensayo y defensa oral.

La participación académica de José Sosa no implica copropiedad ni autoría sobre el desarrollo histórico del producto.

## Cadencia Comprimida

### Sprint 1

- Periodo: 24 al 28 de julio de 2026
- Objetivo: cerrar definición del negocio, requisitos, organización Scrum, diagramas iniciales y mejora funcional.

### Sprint 2

- Periodo: 29 de julio al 2 de agosto de 2026
- Objetivo: completar modelado, factibilidad, riesgos, pruebas y los tres entregables finales.

### Cierre

- 3 de agosto: ensayo, revisión integral, grabación y cierre.
- 4 de agosto: contingencia y entrega antes de las 18:00.

## Ceremonias Adaptadas

| Ceremonia | Aplicación |
| --- | --- |
| Planificación del Sprint | Inicio de cada sprint; selección de tareas, responsables, dependencias y meta |
| Daily Scrum | Seguimiento breve diario, presencial o por mensaje, con avance, siguiente acción y bloqueo |
| Refinamiento | Revisión puntual cuando una historia o criterio necesite mayor claridad |
| Sprint Review | Verificación del incremento y de los documentos terminados al cierre de cada sprint |
| Retrospectiva | Registro breve de lo que funcionó, dificultades y ajuste para el siguiente periodo |

Por tratarse de un equipo académico de dos personas y un periodo corto, las ceremonias serán breves y sus resultados se conservarán mediante Jira y una bitácora resumida.

## Épica 1: Formalización Académica De SendaDocs

### Objetivo

Analizar, actualizar y consolidar SendaDocs en un documento técnico, una presentación oral y un video resumen alineados con los contenidos del curso.

### Criterios De Éxito

- documento técnico completo y coherente con el sistema real;
- requisitos, diagramas, factibilidad, riesgos y pruebas trazables;
- presentación preparada para defensa oral;
- video resumen con duración máxima de cinco minutos;
- información operativa real anonimizada.

### Incidencias Propuestas

| # | Tipo | Resumen | Responsable | Sprint | SP | Estado al 27 de julio |
| ---: | --- | --- | --- | --- | ---: | --- |
| 1 | Tarea | Consolidar contexto, problema, clientes y alcance de SendaDocs | José Antonio | Sprint 1 | 3 | Realizado |
| 2 | Tarea | Configurar Scrum, roles, ceremonias y backlog en Jira | José Antonio | Sprint 1 | 3 | Realizado |
| 3 | Historia | Actualizar requisitos funcionales, no funcionales y criterios de aceptación | José Antonio | Sprint 1 | 5 | En curso |
| 4 | Tarea | Crear diagramas de casos de uso y flujo de datos | José Antonio | Sprint 1 | 5 | En curso |
| 5 | Tarea | Revisar requisitos y diagramas iniciales | José Sosa | Sprint 1 | 3 | Pendiente |
| 6 | Tarea | Crear diagramas de actividad, clases, arquitectura y despliegue | José Antonio | Sprint 2 | 8 | Pendiente |
| 7 | Tarea | Elaborar factibilidad, presupuesto, ruta crítica, riesgos y métricas | José Antonio | Sprint 1 | 8 | Pendiente |
| 8 | Tarea | Ejecutar pruebas y elaborar reporte de calidad y rendimiento | José Antonio | Sprint 2 | 5 | Pendiente |
| 9 | Tarea | Revisar evidencias de pruebas y consistencia documental | José Sosa | Sprint 2 | 3 | Pendiente |
| 10 | Tarea | Compilar y dar formato APA 7 al documento técnico final | José Antonio | Sprint 2 | 8 | Pendiente |
| 11 | Tarea | Revisar el documento final y registrar correcciones | José Sosa | Sprint 2 | 3 | Pendiente |
| 12 | Tarea | Preparar y ensayar la presentación oral | José Sosa | Sprint 2 | 5 | Pendiente |
| 13 | Tarea | Preparar, grabar y validar el video resumen de cinco minutos | José Antonio y José Sosa | Sprint 2 | 5 | Pendiente |

Total estimado de la épica: `64 Story Points`.

## Épica 2: Consolidación De Análisis Documental En El Dashboard

### Objetivo

Trasladar al Dashboard las visualizaciones útiles del Explorador de documentos para reducir navegación y concentrar la lectura operativa en la pantalla principal.

### Criterios De Éxito

- mostrar evolución mensual por moneda;
- mostrar principales proveedores con saldo pendiente;
- mostrar distribución de documentos por estado;
- conservar permisos y contratos existentes;
- mantener disponible el Explorador durante la validación;
- aprobar pruebas y revisión visual.

### Incidencias Propuestas

| # | Tipo | Resumen | Responsable | Sprint | SP | Estado al 27 de julio |
| ---: | --- | --- | --- | --- | ---: | --- |
| 1 | Historia | Mostrar análisis documental del Explorador en el Dashboard | José Antonio | Sprint 1 | 5 | Realizado |
| 2 | Tarea | Verificar pruebas, construcción y comportamiento visual de la mejora | José Antonio | Sprint 1 | 3 | Realizado |
| 3 | Tarea | Revisar criterios de aceptación y evidencia de la mejora | José Sosa | Sprint 1 | 2 | Pendiente |

Total estimado de la épica: `10 Story Points`.

Total general planificado: `74 Story Points`.

## Criterios De Aceptación Generales Para Jira

Cada incidencia deberá incluir:

- contexto y propósito;
- requisitos o actividades;
- criterios de aceptación verificables;
- responsable;
- Story Points;
- sprint;
- relación con la épica correspondiente;
- evidencia o enlace al artefacto cuando se complete.

## Priorización

- `Máxima`: entregables o actividades que bloquean la fecha del 4 de agosto.
- `Alta`: requisitos, diagramas, pruebas y revisión necesarios para completar los entregables.
- `Media`: mejoras de calidad o presentación que no bloquean el contenido obligatorio.
- `Fuera de alcance`: cotizaciones, acceso externo y eliminación del Explorador.
