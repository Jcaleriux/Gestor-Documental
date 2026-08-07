# Factibilidad, Presupuesto, Ruta Crítica, Riesgos Y Métricas

## Control Del Artefacto

- Proyecto: `SendaDocs`
- Curso: Análisis de Sistemas
- Responsable de elaboración: José Antonio Ramírez Calero
- Responsable de revisión académica: José Sosa
- Fecha de referencia: 27 de julio de 2026
- Incidencia relacionada: `SCRUM-9`
- Estado: versión base completa, pendiente de revisión por pares
- Cronograma editable: [FigJam de la práctica](https://www.figma.com/board/O9JU6rvEnyOmICeRJk7g3P)

## Resumen Ejecutivo

La práctica y el producto son técnicamente factibles porque SendaDocs ya cuenta
con una aplicación funcional, una arquitectura verificable, suites de pruebas y
un entorno local de desarrollo y preproducción. La entrega académica no depende
de construir el sistema desde cero, sino de formalizar, modelar, probar y
presentar un producto existente.

La factibilidad económica se apoya principalmente en recursos ya disponibles.
No se registran pagos directos de hosting ni herramientas específicas del
proyecto. El principal costo es el tiempo de José Antonio Ramírez Calero,
expresado como costo de oportunidad y no como salida de efectivo.

La ruta crítica termina el 3 de agosto y reserva el 4 de agosto únicamente para
correcciones y entrega antes de las 18:00.

## Supuestos Y Límites

1. La fecha oficial de entrega es el 4 de agosto de 2026 a las 18:00.
2. José Antonio elabora los artefactos técnicos y José Sosa realiza las
   revisiones académicas que le corresponden.
3. El equipo utilizará infraestructura, licencias y dispositivos ya
   disponibles.
4. No se contratará hosting ni se realizará un despliegue formal para esta
   entrega.
5. Azure se presenta como arquitectura objetivo, no como estado actual.
6. Los Story Points miden esfuerzo relativo y no se convierten directamente en
   horas o dinero.
7. Los datos de evidencia se anonimizan.
8. Las cifras históricas de tiempo son estimaciones académicas, no horas
   facturadas.

## Factibilidad Técnica

### Capacidades Disponibles

| Componente | Evidencia vigente | Evaluación |
| --- | --- | --- |
| Frontend | React, Vite, rutas con carga diferida y build de producción | Factible |
| Backend | Node.js, Express, casos de uso, repositorios y validaciones | Factible |
| Persistencia | PostgreSQL y almacenamiento de archivos en filesystem | Factible en entorno controlado |
| Seguridad | JWT, permisos por rol y acceso por sociedades | Factible para el alcance |
| Documentos | Facturas, notas de crédito, tiquetes, mensajes y archivos | Implementado |
| Workflow | Contabilización, trámites, aprobaciones, retenciones y pagos | Implementado |
| Trazabilidad | Auditoría, estados, comentarios y versiones | Implementado |
| Reportes | Dashboard, exportaciones y análisis por moneda | Implementado |
| Pruebas | Suites backend y frontend más verificaciones focalizadas | Disponible |
| Preproducción | Perfil local separado con readiness y smoke checks | Disponible |

### Restricciones Técnicas

- PostgreSQL continúa configurado directamente desde `backend/db/index.js`.
- Los archivos operativos siguen en almacenamiento local.
- La ingesta por correo no está consolidada como módulo administrable de extremo
  a extremo desde la interfaz.
- No existe despliegue formal, alta disponibilidad ni monitoreo productivo.
- No existe MFA ni firma digital certificada.
- La cobertura frontend no incluye automáticamente todos los componentes JSX.
- El bundle contiene un chunk grande asociado a `exceljs`.

### Conclusión Técnica

La solución es factible para demostración, pruebas y análisis académico. Un
despliegue productivo requeriría trabajo adicional de seguridad, infraestructura,
observabilidad, respaldos y validación operativa.

## Factibilidad Operativa

SendaDocs responde a un proceso existente y reconocible para contabilidad,
tesorería y gerencias. La adopción es operativamente factible porque:

- centraliza documentos y estados que antes estaban fragmentados;
- conserva el flujo desde recepción hasta pago;
- separa responsabilidades mediante permisos y sociedades;
- mantiene evidencia de decisiones y cambios;
- ofrece Dashboard y reportes para seguimiento;
- permite una introducción gradual en un entorno controlado.

Los principales retos operativos son la calidad de datos, la capacitación, la
disciplina para mantener estados y la dependencia de procesos todavía apoyados
por correo o controles manuales.

## Factibilidad Organizacional Y Académica

| Elemento | Evaluación |
| --- | --- |
| Propiedad del producto | José Antonio es propietario y desarrollador principal. |
| Equipo académico | Dos estudiantes con responsabilidades diferenciadas. |
| Acceso a evidencia | Repositorio, Jira, aplicación y documentación disponibles. |
| Alcance | Acotado a formalización, mejora, pruebas y entregables. |
| Dependencias externas | Bajas; no se requiere contratación ni acceso público. |
| Riesgo de atribución | Controlado al separar el trabajo de José Antonio y José Sosa. |

La entrega es viable si las revisiones de José Sosa ocurren en las fechas
planificadas y los artefactos se congelan antes de la revisión final.

## Factibilidad Legal, Ética Y De Privacidad

La práctica utiliza información de un contexto empresarial real, por lo que:

- no debe exponer nombres de empresas, sociedades o personas operativas;
- no debe publicar correos, identificaciones, facturas ni datos fiscales reales;
- las capturas deben utilizar información anonimizada;
- la marca anterior solo puede mencionarse como contexto histórico;
- las capacidades futuras no deben presentarse como implementadas;
- el documento debe distinguir estimaciones de costos reales.

La evaluación académica no sustituye una revisión legal, contractual o de
protección de datos para producción.

## Recursos

### Recursos Humanos

| Recurso | Responsabilidad |
| --- | --- |
| José Antonio Ramírez Calero | Alcance, requisitos, arquitectura, implementación, pruebas, documento y validación funcional. |
| José Sosa | Scrum Master académico, revisión de requisitos, diagramas, pruebas y documento; presentación y defensa. |
| Docente | Evaluación académica y criterios del curso. |
| Usuarios operativos | Fuente de contexto y validación futura; no participan directamente en esta entrega. |

### Recursos Técnicos

- computadora de desarrollo existente;
- Node.js, pnpm, React, Vite, Express y PostgreSQL;
- repositorio Git local;
- Jira Cloud gratuito para backlog y sprints;
- FigJam para diagramas editables;
- Microsoft Word o herramienta compatible para el documento;
- navegador, cámara y micrófono para presentación y video.

## Presupuesto

### Costo Histórico Estimado

El periodo verificable comprende del 20 de febrero al 24 de julio de 2026,
equivalente a 22 semanas.

| Concepto | Cálculo | Monto |
| --- | ---: | ---: |
| Dedicación histórica estimada | 22 semanas × 10 horas | 220 horas |
| Valor de referencia | 220 horas × ₡4.000 | ₡880.000 |
| Hosting pagado | Sin pagos registrados | ₡0 |
| Herramientas pagadas específicamente | Sin pagos registrados | ₡0 |
| Costo monetario directo conocido | Hosting + herramientas | ₡0 |
| Costo de oportunidad histórico estimado | Tiempo × valor de referencia | ₡880.000 |

El costo de oportunidad no representa un pago realizado. Es una valoración
académica del tiempo invertido.

### Presupuesto Incremental De La Entrega

| Recurso | Costo directo esperado | Observación |
| --- | ---: | --- |
| Jira Cloud | ₡0 | Plan gratuito disponible |
| FigJam | ₡0 | Uso dentro del plan disponible |
| Repositorio y herramientas de desarrollo | ₡0 | Ya instaladas o de código abierto |
| Hosting para la entrega | ₡0 | No se realizará despliegue formal |
| Equipo, cámara y micrófono | ₡0 incremental | Recursos existentes |
| Tiempo de los estudiantes | No fijado como pago | Se controla por actividades y Story Points |

No se asigna un monto adicional ficticio al trabajo académico pendiente. Si el
curso requiere monetizarlo, deberá registrarse primero el tiempo real utilizado
y aplicar la tarifa de referencia de ₡4.000 por hora.

### Distribución Del Esfuerzo Relativo

| Épica | Story Points |
| --- | ---: |
| Proyecto - Análisis de sistemas | 64 |
| Consolidación de análisis documental en el Dashboard | 10 |
| Total | 74 |

Después del ajuste de sprints:

- Sprint 1: 37 Story Points;
- Sprint 2: 37 Story Points.

Esta distribución equilibra esfuerzo relativo, no horas exactas.

## Ruta Crítica

### Dependencias

| ID | Actividad | Fecha objetivo | Depende de | Responsable |
| --- | --- | --- | --- | --- |
| RC-01 | Requisitos y criterios | 27 jul | Definición del negocio | José Antonio |
| RC-02 | Casos de uso y flujo de datos | 27-28 jul | RC-01 | José Antonio |
| RC-03 | Revisión inicial | 28 jul | RC-01 y RC-02 | José Sosa |
| RC-04 | Diagramas técnicos | 29 jul | RC-02 | José Antonio |
| RC-05 | Factibilidad, riesgos y métricas | 30 jul | RC-01 | José Antonio |
| RC-06 | Pruebas y reporte de calidad | 31 jul | Mejora y modelado suficiente | José Antonio |
| RC-07 | Revisión de pruebas | 31 jul | RC-06 | José Sosa |
| RC-08 | Documento técnico y APA 7 | 1-2 ago | RC-03 a RC-07 | José Antonio |
| RC-09 | Revisión final y correcciones | 3 ago | RC-08 | José Sosa y José Antonio |
| RC-10 | Presentación y video | 3 ago | RC-08 | Ambos |
| RC-11 | Entrega | 4 ago antes de 18:00 | RC-09 y RC-10 | Ambos |

La cadena de mayor riesgo es:

`RC-01 → RC-02 → RC-04 → RC-06 → RC-08 → RC-09 → RC-10 → RC-11`

`RC-05` puede ejecutarse parcialmente en paralelo, pero debe terminar antes de
compilar el documento. Las revisiones de José Sosa son hitos de aprobación y no
deben omitirse.

### Gantt

```mermaid
gantt
  title Ruta crítica de la práctica SendaDocs
  dateFormat YYYY-MM-DD
  section Sprint 1
  Requisitos y criterios :req, 2026-07-27, 1d
  Casos de uso y flujo de datos :use, after req, 1d
  Revisión inicial de José Sosa :rev1, after use, 1d
  section Sprint 2
  Diagramas técnicos :diag, 2026-07-29, 1d
  Factibilidad riesgos y métricas :fact, 2026-07-30, 1d
  Pruebas y reporte de calidad :test, 2026-07-31, 1d
  Documento técnico y APA 7 :doc, after test, 2d
  Revisión final de José Sosa :rev2, after doc, 1d
  Presentación y video :media, after rev2, 1d
  section Entrega
  Contingencia y entrega :milestone, delivery, 2026-08-04, 0d
```

## Registro De Riesgos

Escala:

- probabilidad: baja, media o alta;
- impacto: bajo, medio, alto o crítico;
- exposición: valoración combinada para priorizar la respuesta.

| ID | Riesgo | Prob. | Impacto | Exposición | Respuesta y mitigación | Contingencia | Responsable |
| --- | --- | --- | --- | --- | --- | --- | --- |
| R-01 | Retraso en revisión de José Sosa | Media | Crítico | Alta | Entregar lotes pequeños y avisar con anticipación | José Antonio registra pendientes y continúa artefactos no bloqueados | Ambos |
| R-02 | Alcance documental excesivo | Alta | Alto | Alta | Usar flujo principal y separar anexos | Reducir detalle secundario sin omitir contenido obligatorio | José Antonio |
| R-03 | Evidencia técnica desactualizada | Media | Alto | Alta | Validar contra código, pruebas y Jira | Etiquetar incertidumbre y corregir antes de compilar | José Antonio |
| R-04 | Confundir arquitectura objetivo con actual | Media | Alto | Alta | Rotular estado actual y futuro en todos los diagramas | Retirar afirmaciones no verificables | José Antonio |
| R-05 | Exposición de datos reales | Media | Crítico | Alta | Anonimizar texto, tablas y capturas | Sustituir la evidencia afectada antes de entregar | Ambos |
| R-06 | Fallo de build o pruebas | Media | Alto | Alta | Ejecutar verificaciones antes de cerrar tareas | Corregir o documentar el defecto y su impacto | José Antonio |
| R-07 | Dependencia del entorno local | Alta | Medio | Alta | Conservar pasos reproducibles y PDF final | Presentar capturas y evidencia grabada si la demo falla | José Antonio |
| R-08 | Corrupción o pérdida de archivos | Baja | Crítico | Media | Mantener copias y no tocar almacenamiento operativo | Restaurar desde copia validada | José Antonio |
| R-09 | Mezcla de montos CRC y USD | Media | Crítico | Alta | Aplicar multicurrency-first y pruebas por moneda | Bloquear el cierre del cambio afectado | José Antonio |
| R-10 | Estados de Jira sin evidencia | Alta | Medio | Alta | Vincular cada cierre con un artefacto o prueba | Reabrir la actividad y completar evidencia | José Antonio |
| R-11 | Video superior a cinco minutos | Media | Alto | Alta | Guion cronometrado y ensayo | Recortar secciones no esenciales y volver a exportar | Ambos |
| R-12 | Documento sin formato APA 7 consistente | Media | Alto | Alta | Aplicar plantilla y revisión final | Corregir portada, citas, referencias y numeración el 3 de agosto | Ambos |
| R-13 | Confusión de autoría o responsabilidades | Media | Alto | Alta | Mantener responsables explícitos en Jira y documentos | Corregir atribuciones antes de entregar | Ambos |
| R-14 | Ausencia de métricas reales de rendimiento | Alta | Medio | Alta | Medir lo disponible y declarar límites | Presentar plan de medición futuro sin inventar resultados | José Antonio |

## Métricas Clave

### Métricas De Producto

| ID | Métrica | Fórmula o método | Meta académica |
| --- | --- | --- | --- |
| MP-01 | Documentos con trazabilidad completa | documentos con historial / documentos revisados × 100 | Evidenciar el flujo seleccionado |
| MP-02 | Separación de moneda | agregados con moneda explícita / agregados monetarios × 100 | 100 % |
| MP-03 | Cobertura del flujo principal | etapas demostrables / 7 etapas definidas × 100 | 100 % en la demostración |
| MP-04 | Visualizaciones consolidadas | visualizaciones aceptadas / 3 × 100 | 100 % |
| MP-05 | Errores recuperables del Dashboard | escenarios con mensaje recuperable / escenarios probados | 100 % de los probados |

### Métricas De Proceso

| ID | Métrica | Fórmula o método | Meta |
| --- | --- | --- | --- |
| MC-01 | Avance del sprint | SP terminados / SP planificados × 100 | Seguimiento diario |
| MC-02 | Actividades con responsable | actividades asignadas / actividades activas × 100 | 100 % antes de iniciar cada actividad |
| MC-03 | Actividades con evidencia | actividades cerradas con enlace / actividades cerradas × 100 | 100 % |
| MC-04 | Cumplimiento de revisión | revisiones realizadas / revisiones planificadas × 100 | 100 % |
| MC-05 | Desviación del cronograma | fecha real menos fecha planificada | Máximo un día sin consumir la contingencia final |
| MC-06 | Trabajo reabierto | actividades reabiertas / actividades cerradas × 100 | Menor a 10 % |

### Métricas De Calidad

| ID | Métrica | Fórmula o método | Meta |
| --- | --- | --- | --- |
| MQ-01 | Pruebas focalizadas aprobadas | pruebas aprobadas / ejecutadas × 100 | 100 % |
| MQ-02 | Build de producción | resultado del comando de build | Aprobado |
| MQ-03 | Lint | errores de ESLint | 0 |
| MQ-04 | Trazabilidad de requisitos | requisitos vinculados / requisitos Must × 100 | 100 % |
| MQ-05 | Diagramas revisados | diagramas revisados / diagramas obligatorios × 100 | 100 % |
| MQ-06 | Defectos críticos abiertos | conteo al cierre | 0 |
| MQ-07 | Datos identificables en la entrega | hallazgos durante revisión | 0 |

### Métricas De Rendimiento Propuestas

La evidencia actual no permite afirmar tiempos productivos representativos.
Durante `SCRUM-10` se deben registrar:

- tiempo de respuesta de login;
- tiempo de carga del Dashboard;
- tiempo de consulta de facturas;
- tiempo de apertura de un trámite;
- duración del build;
- tamaño de los principales chunks;
- volumen de datos utilizado en cada medición.

Las mediciones deberán indicar equipo, entorno, fecha, número de repeticiones y
limitaciones. No se establecerá un SLA productivo a partir de una sola ejecución
local.

## Criterios De Decisión

La entrega se considera viable si:

1. no quedan artefactos obligatorios sin responsable;
2. los requisitos y diagramas reflejan el código vigente;
3. las pruebas críticas y el build aprueban;
4. no hay datos identificables;
5. el documento, presentación y video están listos el 3 de agosto;
6. el 4 de agosto se utiliza solo para contingencia y entrega.

## Definition Of Done De SCRUM-9

`SCRUM-9` puede considerarse terminado cuando:

1. estén evaluadas factibilidad técnica, operativa, organizacional y de
   privacidad;
2. el presupuesto distinga costo directo y costo de oportunidad;
3. la ruta crítica muestre dependencias, responsables y fechas;
4. exista un registro priorizado de riesgos con mitigación y contingencia;
5. existan métricas de producto, proceso, calidad y rendimiento;
6. José Sosa revise el contenido y registre observaciones o conformidad.

Los puntos 1 a 5 quedan cubiertos por esta versión. El punto 6 permanece
pendiente de revisión por pares.
