# Reporte De Pruebas, Calidad Y Rendimiento De SendaDocs

## Control Del Artefacto

- Fecha de ejecución: 27 de julio de 2026
- Responsable de ejecución y documentación: José Antonio Ramírez Calero
- Responsable de revisión académica: José Sosa
- Incidencia relacionada: `SCRUM-10`
- Estado: evidencia técnica completa, pendiente de revisión por pares
- Entorno: equipo local de desarrollo, Windows, Node.js y PostgreSQL local

## Objetivo

Comprobar de forma reproducible la estabilidad del backend, el frontend, la
estructura local de la base de datos y la mejora del Dashboard. Este reporte
registra resultados observados; no presenta como medidos valores que no fueron
obtenidos en la ejecución.

## Alcance

La verificación cubrió:

1. suite completa de pruebas automatizadas del backend;
2. suite completa de pruebas automatizadas del frontend;
3. pruebas específicas del Dashboard y del Explorador documental;
4. análisis estático del frontend;
5. compilación de producción del frontend;
6. inspección de la estructura de PostgreSQL;
7. tamaños de los artefactos generados y tiempos informados por las herramientas.

No se modificaron datos, contratos HTTP, permisos ni estructura de base de datos.

## Resumen Ejecutivo

| Control | Resultado | Evidencia principal |
| --- | --- | --- |
| Pruebas backend | Aprobado | 335 de 335 pruebas; 70 de 70 suites |
| Pruebas frontend | Aprobado | 296 de 296 pruebas |
| Pruebas específicas del Dashboard | Aprobado | 10 de 10 pruebas |
| Análisis estático | Aprobado | ESLint finalizó con código 0 |
| Compilación de producción | Aprobado con observación | 315 módulos; 32,12 s |
| Estructura de PostgreSQL | Aprobado | 43 tablas inspeccionadas; código 0 |
| Carga productiva y concurrencia | No ejecutado | Requiere ambiente y datos controlados |

Resultado agregado de pruebas automatizadas registradas: **631 aprobadas y
ninguna fallida**. Las 10 pruebas específicas del Dashboard forman parte de las
pruebas del frontend y se informan separadamente por trazabilidad, no se suman
otra vez al total.

## Procedimiento Y Resultados

### 1. Backend

Comando reproducible, ejecutado desde `backend/`:

```powershell
node node_modules/jest/bin/jest.js --runInBand
```

Resultado observado:

- 70 suites aprobadas de 70;
- 335 pruebas aprobadas de 335;
- 0 pruebas fallidas;
- 0 instantáneas;
- tiempo informado por Jest: 93,207 segundos;
- código de salida: 0.

La suite incluyó reglas y casos de uso de facturas, contabilización, trámites,
reservas, proveedores, usuarios, permisos, auditoría, documentos, Dashboard,
Explorador documental, rutas, repositorios, configuración y controles de
liberación.

### 2. Frontend

Comando reproducible, ejecutado desde `frontend/`:

```powershell
node tests/run-ci-suite.js
```

Resultado observado:

- 296 pruebas aprobadas de 296;
- 0 pruebas fallidas;
- 0 canceladas;
- 0 omitidas;
- duración informada: 33,412 segundos;
- código de salida: 0.

La suite cubrió navegación, sesión, permisos, Dashboard, facturas, notas de
crédito, tiquetes, trámites, reservas, centros de costo, documentos protegidos,
reportes y modelos de vista.

### 3. Mejora Del Dashboard

Comando específico ejecutado desde `frontend/`:

```powershell
node --test tests/hooks/useDashboard.test.js tests/explorador/exploradorDocumentosView.test.js tests/dashboard/dashboardViewModel.test.js
```

Resultado:

- 10 pruebas aprobadas;
- 0 pruebas fallidas.

Se verificó que:

- el Dashboard carga el resumen y los documentos recientes;
- reinicia correctamente su estado cuando no hay sociedad seleccionada;
- informa contratos incompatibles del resumen o de la cola;
- la vista general no depende del rol para definir sus tarjetas;
- los valores monetarios permanecen separados por moneda;
- la serie temporal se limita a los meses recientes;
- los centros de costo se combinan sin duplicados;
- el Explorador presenta sus resúmenes de manera consistente.

La descripción funcional y visual de esta mejora se encuentra en
`docs/practica_analisis_sistemas/01_mejora_dashboard_graficos.md`.

### 4. Análisis Estático

Comando ejecutado desde `frontend/`:

```powershell
node node_modules/eslint/bin/eslint.js .
```

Resultado:

- ningún error informado;
- código de salida: 0.

Este control comprueba las reglas estáticas configuradas en el proyecto. No
sustituye las pruebas funcionales ni la revisión humana.

### 5. Compilación De Producción

Comando ejecutado desde `frontend/`:

```powershell
node node_modules/vite/bin/vite.js build
```

Resultado:

- 315 módulos transformados;
- compilación aprobada;
- tiempo informado por Vite: 32,12 segundos;
- código de salida: 0.

Artefactos relevantes:

| Artefacto | Tamaño | Comprimido con gzip |
| --- | ---: | ---: |
| JavaScript principal | 337,53 kB | 109,17 kB |
| Hoja de estilos principal | 330,90 kB | 47,74 kB |
| `exceljs.min` | 937,15 kB | 270,80 kB |
| Pantalla Dashboard | 7,87 kB | 2,77 kB |
| Explorador documental | 9,50 kB | 2,61 kB |

Vite emitió una advertencia porque `exceljs.min` supera 500 kB después de la
minificación. La compilación no falló y las pantallas ya se cargan mediante
importaciones diferidas, pero este paquete representa una oportunidad real de
optimización.

Recomendación: comprobar que las funciones de exportación carguen `exceljs`
únicamente cuando la persona solicite generar un archivo. Antes de cambiar la
estrategia de empaquetado debe medirse el efecto en un navegador y confirmarse
que no se altera ningún reporte.

### 6. Estructura De PostgreSQL

Comando de solo lectura ejecutado desde `backend/`:

```powershell
node db/check_structure.js
```

Resultado:

- conexión local disponible;
- 43 tablas inspeccionadas;
- columnas, restricciones e índices enumerados;
- duración externa observada: 2,12 segundos;
- código de salida: 0.

Este resultado confirma que la herramienta pudo leer la estructura del ambiente
local. No demuestra por sí solo que un ambiente de producción esté actualizado.

## Evaluación De Calidad

### Fortalezas Comprobadas

- Las dos suites completas finalizan sin fallos.
- El Dashboard dispone de pruebas dirigidas para datos, errores y presentación.
- El análisis estático no reporta infracciones.
- La aplicación puede generar una compilación de producción.
- La base local responde y expone sus restricciones e índices.
- Las rutas grandes del frontend conservan carga diferida.

### Hallazgos Y Prioridad

| ID | Hallazgo | Prioridad | Acción propuesta |
| --- | --- | --- | --- |
| H-01 | `exceljs.min` pesa 937,15 kB | Media | Validar carga bajo demanda y medir el efecto |
| H-02 | No se ejecutó prueba de carga concurrente | Media antes de producción | Preparar ambiente, volumen y umbrales |
| H-03 | La inspección de DB corresponde al entorno local | Baja para la entrega académica | Repetir en preproducción antes de liberar |
| H-04 | La revisión humana de SCRUM-10 está pendiente | Alta para cerrar la tarea | Solicitar revisión a José Sosa |

No se identificaron defectos bloqueantes en los controles ejecutados.

## Rendimiento: Interpretación Correcta

Los tiempos de Jest, Node, Vite y la inspección de base de datos sirven para
reproducir esta ejecución local y detectar regresiones grandes. No equivalen al
tiempo que percibe una persona usuaria en producción porque faltan latencia de
red, volumen representativo, concurrencia, caché, características del servidor y
mediciones del navegador.

Por ello no se afirma un SLA ni un tiempo de respuesta productivo. Para obtenerlo
se necesita:

1. un ambiente de preproducción equivalente al objetivo;
2. datos anonimizados y con volumen representativo;
3. escenarios de consulta, carga, aprobación y descarga;
4. percentiles p50, p95 y p99;
5. medición de errores, CPU, memoria, base de datos y almacenamiento;
6. criterios de aceptación definidos antes de ejecutar la prueba.

## Criterios De Aceptación De SCRUM-10

| Criterio | Estado | Evidencia |
| --- | --- | --- |
| Verificaciones reproducibles del backend | Cumplido | 335/335 |
| Verificaciones reproducibles del frontend | Cumplido | 296/296 |
| Verificación de la mejora seleccionada | Cumplido | 10/10 del Dashboard |
| Resultados y comandos documentados | Cumplido | Este reporte |
| Limitaciones documentadas | Cumplido | Secciones de hallazgos y rendimiento |
| Evidencia de compilación y calidad estática | Cumplido | Vite y ESLint con código 0 |
| Revisión por pares | Pendiente | Requiere confirmación de José Sosa |

## Definition Of Done De SCRUM-10

La evidencia técnica base está completa. La actividad debe permanecer **En
curso** hasta que José Sosa revise este reporte y se registre su conformidad o
sus observaciones en Jira. Si la revisión solicita cambios, deben aplicarse y
repetirse los controles afectados antes de mover la actividad a terminada.
