# Práctica De Análisis De Sistemas - Plan Y Auditoría Inicial

## Control Del Entregable

- Proyecto analizado: `SendaDocs`
- Institución: Universidad Politécnica Internacional
- Curso: Análisis de Sistemas
- Docente: Javier Mata Guerrero
- Estudiantes: José Antonio Ramírez Calero y José Sosa
- Modalidad: trabajo grupal
- Fecha de inicio del plan: 24 de julio de 2026
- Fecha límite oficial: 4 de agosto de 2026 a las 18:00
- Fecha interna objetivo: 3 de agosto de 2026
- Margen de contingencia: 4 de agosto hasta las 18:00
- Norma de presentación y referencias: APA 7
- Formato editable: Microsoft Word
- Formato final: PDF

## Productos Finales

1. Documento técnico completo en PDF, con portada, índice y numeración.
2. Presentación oral con cámara encendida y apoyo visual.
3. Video resumen del proyecto con una duración máxima de cinco minutos.

## Diagnóstico Inicial

SendaDocs ya cuenta con una implementación funcional y una base documental considerable. La práctica no debe presentarse como la construcción ficticia de un sistema nuevo, sino como el análisis, formalización y planificación académica de un producto existente.

La estrategia será reutilizar evidencia real del repositorio, actualizarla cuando esté desfasada y crear únicamente los artefactos académicos faltantes. Las estimaciones, riesgos y decisiones deberán distinguir entre:

- trabajo histórico ya realizado;
- estado actual verificable;
- trabajo necesario para completar la práctica;
- mejoras futuras del producto que permanecerán en el backlog.

## Decisiones Confirmadas

- Las presentaciones existentes se utilizarán únicamente como guía y fuente de contenido.
- La presentación académica se reconstruirá con información verificada y vigente.
- Antes de consolidar los entregables se realizará una revisión de marca y consistencia documental.
- El material histórico se conservará como evidencia de evolución, pero no se presentará como estado actual.
- `SendaDocs` es la marca oficial y puede utilizarse en los entregables.
- SendaDocs es un proyecto personal de José Antonio Ramírez Calero utilizado como base de la práctica grupal.
- Los nombres de empresas, sociedades, personas operativas, correos y datos reales se anonimizarán.
- La marca anterior puede mencionarse únicamente para explicar la evolución del producto.
- El flujo principal será recepción de factura, contabilización, trámite, aprobaciones y pago.
- Además de documentar el sistema existente, se implementará una mejora acotada y verificable.
- La documentación general del repositorio también se reorganizará de forma incremental.
- La infraestructura que no esté desplegada se identificará como propuesta u objetivo, nunca como estado actual.
- Azure es el destino futuro previsto, pero SendaDocs todavía no tiene un despliegue formal.
- El sistema se utiliza actualmente como entorno de desarrollo y pruebas.
- La mejora funcional seleccionada es consolidar en el Dashboard los gráficos útiles del Explorador de documentos.
- La eventual eliminación del Explorador se tratará como decisión futura y no forma parte de esta mejora.

## Población Actual Y Proyectada

La consulta agregada de la base local realizada el 24 de julio de 2026 muestra:

- 17 usuarios registrados, todos activos;
- 24 sociedades registradas, todas activas;
- 13 usuarios con al menos una sociedad asignada;
- 99 asignaciones usuario-sociedad.

Para el análisis académico se utilizará una población objetivo de `47 usuarios`:

- 17 usuarios actuales;
- 30 incorporaciones previstas.

La proyección responde a la necesidad de contar como mínimo con un ingeniero o responsable por sociedad, un equipo contable superior a diez personas y usuarios adicionales de soporte, tesorería, proveeduría, administración y aprobación.

Los conteos se utilizarán como evidencia agregada. No se incluirán nombres, correos ni datos identificables de usuarios o sociedades.

## Mejora Funcional Seleccionada

### Problema

El Explorador de documentos contiene visualizaciones útiles, pero su pantalla completa no aporta suficiente valor como módulo independiente. Al mismo tiempo, el Dashboard es el punto natural para la lectura ejecutiva y operativa.

### Propuesta

Reutilizar y adaptar en el Dashboard:

- evolución mensual de documentos por moneda;
- principales proveedores por saldo pendiente;
- distribución de documentos por estado.

### Restricciones

- no eliminar todavía la ruta del Explorador;
- no cambiar permisos, base de datos ni contratos HTTP;
- reutilizar el endpoint y la lógica existente cuando sea seguro;
- preservar el principio `multicurrency-first`;
- agregar pruebas focalizadas y evidencia visual.

### Decisión Futura

Después de validar que el Dashboard cubre el valor de las visualizaciones, la eliminación o deprecación del Explorador podrá evaluarse como un ítem separado del backlog.

## Roles Scrum Propuestos Para La Práctica

- José Antonio Ramírez Calero:
  - propietario intelectual y único dueño del producto SendaDocs;
  - Product Owner;
  - líder técnico y desarrollador principal;
  - responsable de decisiones de alcance y validación funcional.
- José Sosa:
  - integrante únicamente del entregable académico;
  - Scrum Master de la práctica;
  - apoyo en análisis y revisión de requisitos y diagramas;
  - apoyo en pruebas, preparación de la presentación y participación en la defensa oral;
  - sin participación en la propiedad intelectual del producto.
- Equipo de desarrollo:
  - para el producto, la implementación corresponde principalmente a José Antonio;
  - para la práctica, ambos estudiantes colaboran en los artefactos, revisión y defensa según la distribución final acordada.

Esta asignación reconoce que un equipo académico de dos personas necesita combinar responsabilidades, sin atribuir a José Sosa propiedad o desarrollo histórico que no le corresponde.

## Normalización Previa

La reorganización se realizará sin reescribir todo el proyecto ni alterar contratos funcionales. Se aplicará esta clasificación:

1. `Vigente`: coincide con el producto y puede alimentar el documento final.
2. `Actualizar`: es útil, pero tiene fechas, estados, nombres o capturas desfasadas.
3. `Histórico`: explica la evolución, pero no representa el funcionamiento actual.
4. `Pendiente`: corresponde a trabajo futuro y debe vivir en Jira o en el backlog.

La primera revisión detectó como mínimo:

- el `README.md` todavía abre con el nombre genérico “Gestor documental” en lugar de una identidad principal consistente;
- los requerimientos vigentes tienen fecha de referencia del 19 de marzo de 2026;
- la arquitectura actual tiene fecha de referencia del 13 de mayo de 2026;
- los endpoints y flujos fueron documentados en junio, antes de cambios posteriores;
- el sprint 001 todavía figura como “Propuesto” aunque varios de sus elementos ya están hechos;
- existe un archivo orientado a Trello que deberá archivarse o transformarse al adoptar Jira;
- la presentación ejecutiva incluye arquitectura objetivo en Azure y propuestas de piloto que deberán separarse del estado real;
- hay evidencia histórica, datos operativos y documentación académica potencial mezclados bajo `docs/`.

## Matriz Inicial De Cobertura

| Contenido solicitado | Estado inicial | Evidencia disponible | Trabajo pendiente |
| --- | --- | --- | --- |
| Definición del negocio, problema, clientes y funcionamiento | Completo | Visión de producto, alcance y definición académica confirmada | Incorporar al documento técnico final |
| Roles Scrum | Parcial | Guía Scrum con responsabilidades genéricas | Asignar personas o roles reales para la práctica |
| Tablero y backlog | Avanzado | Dos épicas, 16 actividades, dos sprints y 74 Story Points registrados en Jira | Asignar personas cuando José Sosa acepte la invitación y mantener estados/evidencias actualizados |
| Ceremonias Scrum | Parcial | Cadencia sugerida en la guía Scrum | Adaptar ceremonias al periodo corto y documentar evidencias |
| Historias de usuario y priorización | Parcial | Backlog funcional y plantillas | Convertir alcance seleccionado a historias formales y criterios de aceptación |
| Estimaciones, recursos, presupuesto y puntos de historia | Bajo | Business case histórico con costos y ROI preliminares | Validar supuestos, estimar el alcance académico y asignar puntos |
| Arquitectura del sistema | Alto | Documentación AS-IS, capas, módulos, DB y decisiones | Actualizar fecha, sintetizar y convertir a diagrama vigente |
| Casos de uso y flujo de datos | Bajo | Un caso de uso histórico y diagramas antiguos | Crear catálogo y diagramas actuales |
| Requisitos funcionales y no funcionales | Parcial alto | Requerimientos vigentes, endpoints, seguridad y operación | Consolidar, numerar, trazar y actualizar |
| Roles y permisos | Alto | Matriz de permisos y controles por sociedad | Completar matriz resumida Rol x Permiso x Sociedad |
| Requisitos técnicos | Alto | Stack, capas, endpoints, entorno, despliegue y pruebas | Sintetizar en el documento técnico |
| Diagramas de actividad, clases y despliegue | Bajo | Diagramas históricos de contexto y ERD | Crear versiones vigentes y alineadas al código |
| Factibilidad técnica y económica | Parcial | ROI y costos preliminares del 23 de marzo de 2026 | Revisar supuestos y elaborar análisis defendible |
| Ruta crítica | Ausente | Dependencias dispersas en epics | Crear red de actividades y ruta crítica de la práctica |
| Riesgos, mitigación y contingencia | Parcial | Riesgos dispersos en arquitectura, epics y operación | Crear registro priorizado con responsable, respuesta y contingencia |
| Métricas clave | Parcial bajo | Criterios de éxito y KPIs dispersos | Definir métricas medibles de producto, proceso y calidad |
| Prototipo funcional | Alto | Aplicación implementada y capturas reales | Seleccionar flujo demostrable y preparar evidencia reproducible |
| Pruebas unitarias e integración | Alto | Suites backend y frontend amplias | Ejecutar estado actual y elaborar reporte de resultados |
| Rendimiento y cuellos de botella | Bajo | Recomendaciones generales de observabilidad | Ejecutar análisis acotado y documentar limitaciones |
| Mejoras de interfaz | Parcial alto | UI funcional, capturas y trabajo reciente de accesibilidad/tema | Seleccionar mejoras ya implementadas y evidencia antes/después si existe |
| Documento final | Ausente como producto unificado | Documentación fuente abundante | Compilar DOCX, verificar visualmente y exportar PDF |
| Presentación oral | Parcial alto | Presentación ejecutiva HTML de 15 láminas y guion de demo | Adaptar al curso, simplificar y preparar defensa |
| Video de cinco minutos | Parcial | Resumen HTML y capturas reales | Escribir guion cronometrado, grabar y validar duración |

## Cronograma Comprimido

### 24-25 De Julio

- cerrar alcance y datos de portada;
- confirmar definición del negocio y actores;
- fijar estructura del documento final;
- seleccionar el flujo central que se usará como hilo conductor.

### 26-27 De Julio

- consolidar requisitos funcionales y no funcionales;
- definir roles Scrum;
- redactar historias de usuario, criterios, prioridades y estimaciones;
- mantener actualizado el proyecto SendaDocs y su backlog confirmado en Jira.

### 28-29 De Julio

- crear diagramas de casos de uso, flujo de datos, actividad, clases y despliegue;
- actualizar arquitectura vigente;
- completar matriz de roles y permisos.

### 30 De Julio

- completar factibilidad técnica y económica;
- definir recursos, presupuesto, ruta crítica, riesgos y métricas.

### 31 De Julio

- ejecutar pruebas y verificaciones;
- documentar prototipo, rendimiento, cuellos de botella y mejoras de UI;
- cerrar anexos y trazabilidad.

### 1-2 De Agosto

- compilar y revisar el documento técnico;
- generar versión final en PDF;
- adaptar la presentación;
- preparar el guion de video de cinco minutos.

### 3 De Agosto

- ensayo de presentación y defensa;
- grabación o cierre del video;
- revisión final de los tres productos.

### 4 De Agosto

- margen exclusivo para correcciones y entrega antes de las 18:00.

## Método De Confirmación Por Partes

Cada parte avanzará con el mismo ciclo:

1. presentar lo encontrado;
2. indicar supuestos y vacíos;
3. hacer preguntas concretas;
4. esperar confirmación;
5. producir o actualizar el artefacto;
6. verificarlo antes de continuar.

## Evidencia Disponible Para Estimar El Costo Histórico

El repositorio permite demostrar actividad, pero no equivale a un registro exacto de horas:

- primer commit conservado: 20 de febrero de 2026;
- último commit actual de la rama principal: 12 de julio de 2026;
- 137 commits alcanzables desde la rama principal;
- 35 fechas distintas con actividad registrada;
- la autoría aparece bajo distintas variantes del nombre de José Antonio Ramírez Calero.

Para calcular un costo histórico real harían falta hojas de tiempo, facturas, pagos o un registro contemporáneo de horas. Si esa evidencia no existe, el documento utilizará el término `costo histórico estimado` y mostrará por separado:

1. horas aproximadas dedicadas por el desarrollador;
2. valor de mercado o costo por hora seleccionado;
3. gastos efectivamente pagados en herramientas, infraestructura o servicios;
4. recursos sin costo monetario directo;
5. rango mínimo, probable y máximo;
6. supuestos y margen de contingencia.

Los commits servirán para validar el periodo y los bloques de trabajo, pero no se convertirán automáticamente en horas.

No se registran pagos de hosting ni de herramientas específicas del proyecto. El costo histórico estimado deberá considerar principalmente:

- horas de análisis y desarrollo;
- reuniones;
- elaboración y revisión de presentaciones;
- levantamiento de requisitos funcionales y no funcionales;
- arquitectura, documentación y pruebas;
- costo de oportunidad del tiempo invertido.

## Estimación Económica Confirmada

La estimación utiliza el periodo comprendido entre el 20 de febrero y el 24 de julio de 2026. Este intervalo equivale a 22 semanas y coincide con el periodo de actividad verificable del repositorio.

| Concepto | Cálculo | Monto estimado |
| --- | ---: | ---: |
| Dedicación promedio | 22 semanas × 10 horas | 220 horas |
| Costo de oportunidad | 220 horas × ₡4.000 | ₡880.000 |
| Hosting pagado | Sin pagos realizados | ₡0 |
| Herramientas pagadas específicamente para el proyecto | Sin pagos realizados | ₡0 |
| Costo histórico estimado al 24 de julio de 2026 | Costo de oportunidad + gastos directos | ₡880.000 |

Las 10 horas semanales representan un promedio: existen semanas sin actividad y otras con una dedicación superior. La estimación comprende análisis, desarrollo, pruebas, reuniones, requisitos funcionales y no funcionales, presentaciones, diagramas y documentación.

El monto no representa una salida de efectivo de ₡880.000, sino el valor económico estimado del tiempo invertido. Por esa razón, el análisis de factibilidad mostrará por separado:

- costo monetario directo conocido: ₡0;
- esfuerzo histórico: 220 horas;
- costo de oportunidad histórico: ₡880.000;
- trabajo pendiente para la entrega académica, que se registrará como proyección y no como costo histórico.

## Parte 1 - Información Pendiente

1. Número o código del grupo, sede y periodo académico, si deben aparecer en la portada.
2. Subtítulo o eslogan oficial de SendaDocs, si existe.
