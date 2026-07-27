# Requisitos Y Criterios De Aceptación De SendaDocs

## Control Del Artefacto

- Proyecto: `SendaDocs`
- Curso: Análisis de Sistemas
- Responsable de elaboración: José Antonio Ramírez Calero
- Responsable de revisión académica: José Sosa
- Fecha de referencia: 27 de julio de 2026
- Incidencia relacionada: `SCRUM-5`
- Estado: versión base completa, pendiente de revisión por pares

## Propósito

Este documento consolida los requisitos funcionales, no funcionales y los
criterios de aceptación del alcance académico de SendaDocs. Describe el sistema
vigente y la mejora de gráficos documentales en el Dashboard. No presenta como
implementadas las capacidades que permanecen en planificación.

## Fuentes De Verdad

La consolidación se apoya en:

- `docs/requerimientos_vigentes.md`;
- `docs/arquitectura/estado_actual.md`;
- `docs/arquitectura/06_matriz_permisos.md`;
- `docs/tecnica/endpoints.md`;
- `docs/principios_transversales.md`;
- `docs/practica_analisis_sistemas/01_mejora_dashboard_graficos.md`;
- rutas, servicios, repositorios y pruebas del código vigente.

Cuando una fuente histórica contradiga al código o a la documentación vigente,
prevalecen estas fuentes de verdad.

## Alcance

SendaDocs es una plataforma web para recibir, organizar, consultar y dar
seguimiento a documentos y procesos operativos. El hilo conductor de la
práctica es:

1. recepción o importación de una factura;
2. identificación de sociedad y proveedor;
3. consulta y enriquecimiento contable;
4. incorporación a un trámite de pago;
5. aprobación por las etapas autorizadas;
6. registro del pago y la trazabilidad;
7. consulta de información operativa en Dashboard y reportes.

La práctica también incluye una mejora acotada: consolidar en el Dashboard las
visualizaciones útiles del Explorador de documentos, sin retirar todavía el
Explorador ni cambiar contratos HTTP, permisos o base de datos.

## Actores

| Actor | Necesidad principal |
| --- | --- |
| Administrador | Configurar usuarios, roles, permisos y sociedades. |
| Contabilidad | Consultar documentos, completar datos contables y respaldos. |
| Tesorería | Preparar y gestionar trámites, retenciones y pagos. |
| Gerencias aprobadoras | Revisar y decidir en las etapas autorizadas. |
| Proveeduría y asistencia | Consultar o apoyar la gestión documental según permisos. |
| Auditor | Consultar acciones, estados, versiones e historial. |
| Usuario gerencial u operativo | Consultar indicadores y tendencias del Dashboard. |

Todos los actores autenticados quedan limitados por sus permisos y por las
sociedades que tengan asignadas.

## Reglas Transversales

1. La moneda es un dato de dominio obligatorio para cualquier monto.
2. Los montos `CRC` y `USD` no se suman ni comparan sin una conversión explícita
   y trazable.
3. El estado documental y el estado del workflow de pago son conceptos
   separados.
4. Los documentos se almacenan en filesystem y la base de datos conserva rutas,
   metadatos y trazabilidad.
5. Las acciones sensibles requieren autenticación, autorización y validación de
   reglas de negocio.
6. Los datos mostrados se filtran por sociedad y permisos del usuario.
7. Los entregables académicos no deben exponer nombres, correos ni datos
   operativos identificables.

## Requisitos Funcionales

La prioridad se expresa con la escala `Must`, `Should`, `Could` y `Won't` para
esta entrega.

### Acceso Y Administración

| ID | Requisito | Prioridad | Estado |
| --- | --- | --- | --- |
| RF-01 | El sistema debe permitir configurar el primer usuario administrador en una instalación sin usuarios activos. | Must | Implementado |
| RF-02 | El sistema debe autenticar usuarios mediante correo y contraseña y mantener una sesión protegida con JWT. | Must | Implementado |
| RF-03 | El administrador debe poder gestionar usuarios, roles y permisos. | Must | Implementado |
| RF-04 | El administrador debe poder asignar una o más sociedades a cada usuario. | Must | Implementado |
| RF-05 | El sistema debe restringir acciones y datos según permisos y sociedades asignadas. | Must | Implementado |

### Gestión Documental

| ID | Requisito | Prioridad | Estado |
| --- | --- | --- | --- |
| RF-06 | El usuario autorizado debe poder consultar facturas, notas de crédito, tiquetes electrónicos y mensajes de Hacienda. | Must | Implementado |
| RF-07 | El usuario autorizado debe poder visualizar o descargar XML, PDF y archivos relacionados sin acceder a rutas físicas inseguras. | Must | Implementado |
| RF-08 | El sistema debe identificar y conservar sociedad, proveedor, tipo documental, moneda y metadatos relevantes. | Must | Implementado |
| RF-09 | El usuario autorizado debe poder consultar comentarios, versiones, estados y auditoría de un documento. | Should | Implementado |
| RF-10 | El sistema debe conservar historial cuando cambie información o estado relevante. | Must | Implementado |

### Contabilización Y Trámites De Pago

| ID | Requisito | Prioridad | Estado |
| --- | --- | --- | --- |
| RF-11 | Contabilidad debe poder registrar fechas, centro de costo, cuenta, proyecto, proveedor, orden de compra, retenciones y respaldos de una factura. | Must | Implementado |
| RF-12 | Un usuario autorizado debe poder crear un trámite con facturas o retenciones de una sociedad. | Must | Implementado |
| RF-13 | El sistema debe permitir decisiones por las etapas de tesorería, gerencia, gerencia contable y gerencia financiera según permisos. | Must | Implementado |
| RF-14 | El sistema debe permitir excluir, reenviar o corregir documentos sin perder el historial del trámite. | Should | Implementado |
| RF-15 | El sistema debe registrar pagos y retenciones conservando documento, moneda, monto y actor. | Must | Implementado |
| RF-16 | El sistema debe gestionar carátulas y su relación con proveedores y facturas cuando el trámite lo requiera. | Should | Implementado |

### Dashboard Y Reportes

| ID | Requisito | Prioridad | Estado |
| --- | --- | --- | --- |
| RF-17 | El Dashboard debe mostrar estadísticas, actividad y documentos recientes para la sociedad seleccionada. | Must | Implementado |
| RF-18 | Los totales e indicadores monetarios deben mostrarse separados por moneda. | Must | Implementado |
| RF-19 | El Dashboard debe mostrar la evolución mensual de documentos por moneda. | Must | Implementado en la mejora |
| RF-20 | El Dashboard debe mostrar los principales proveedores por saldo pendiente de la moneda seleccionada. | Must | Implementado en la mejora |
| RF-21 | El Dashboard debe mostrar la distribución de documentos por estado. | Must | Implementado en la mejora |
| RF-22 | El usuario debe poder alternar entre las monedas disponibles sin mezclar sus montos. | Must | Implementado en la mejora |
| RF-23 | El Explorador de documentos debe permanecer disponible durante la validación de la mejora. | Should | Implementado |
| RF-24 | El sistema debe permitir exportar información operativa de facturas y notas de crédito a Excel. | Should | Implementado |

### Capacidades Parciales O Futuras

| ID | Requisito | Prioridad | Estado |
| --- | --- | --- | --- |
| RF-25 | El sistema debería consolidar la ingesta por correo como flujo administrable de extremo a extremo desde la interfaz. | Could | Parcial |
| RF-26 | El sistema podría ofrecer widgets y colas de trabajo más diferenciados por rol. | Could | Parcial |
| RF-27 | El sistema podría incluir un centro de notificaciones y alertas en tiempo real. | Could | Pendiente |
| RF-28 | El sistema podría incorporar MFA y firma digital certificada. | Won't | Fuera de esta entrega |
| RF-29 | La eliminación del Explorador podrá evaluarse después de validar que no conserve funciones exclusivas. | Won't | Decisión futura |

## Requisitos No Funcionales

| ID | Categoría | Requisito verificable | Prioridad |
| --- | --- | --- | --- |
| RNF-01 | Seguridad | Toda ruta privada debe exigir JWT válido y el permiso mínimo correspondiente. | Must |
| RNF-02 | Autorización | Ningún usuario debe consultar datos de sociedades fuera de su asignación, salvo que posea acceso total. | Must |
| RNF-03 | Contraseñas | Las contraseñas nuevas deben cumplir la política vigente de longitud y complejidad. | Must |
| RNF-04 | Protección de archivos | Las rutas de descarga y vista previa deben impedir escapes del directorio autorizado. | Must |
| RNF-05 | Integridad monetaria | Todo agregado financiero debe conservar la moneda o agruparse por moneda. | Must |
| RNF-06 | Trazabilidad | Los cambios de estado y acciones sensibles deben identificar actor, momento y motivo cuando aplique. | Must |
| RNF-07 | Consistencia | El estado documental no debe sobrescribirse como atajo para representar el workflow de pago. | Must |
| RNF-08 | Usabilidad | La interfaz y los mensajes dirigidos al usuario deben presentarse en español claro. | Should |
| RNF-09 | Recuperación | Un error al cargar las visualizaciones del Dashboard debe mostrar un mensaje recuperable y no bloquear el resto de la pantalla. | Must |
| RNF-10 | Compatibilidad | El frontend debe generar un build de producción correcto con React y Vite. | Must |
| RNF-11 | Mantenibilidad | Los cambios deben preservar contratos públicos y la separación entre rutas, casos de uso, repositorios y dominio. | Should |
| RNF-12 | Calidad | Las áreas modificadas deben aprobar pruebas focalizadas, lint y build antes de considerarse terminadas. | Must |
| RNF-13 | Privacidad | Las evidencias académicas deben anonimizar usuarios, sociedades, correos e identificadores operativos. | Must |
| RNF-14 | Despliegue | El estado actual debe describirse como desarrollo/pruebas local; Azure solo puede presentarse como arquitectura objetivo. | Must |
| RNF-15 | Rendimiento | Las consultas operativas deben paginar o limitar resultados cuando el volumen pueda crecer; la entrega debe registrar las limitaciones no medidas. | Should |

## Criterios De Aceptación Del Flujo Principal

### CA-01: Acceso Autorizado

**Dado** un usuario activo con credenciales válidas, permisos y sociedades
asignadas, **cuando** inicia sesión, **entonces** puede consultar únicamente los
módulos y datos autorizados.

Evidencia esperada:

- respuesta correcta de login y sesión;
- controles de permisos en rutas;
- filtrado por sociedades;
- pruebas de autenticación y autorización.

### CA-02: Consulta Documental

**Dado** un documento perteneciente a una sociedad accesible, **cuando** el
usuario consulta su detalle, **entonces** observa sus metadatos y puede acceder
a sus archivos según sus permisos, sin recibir rutas físicas internas.

### CA-03: Contabilización

**Dado** un usuario con permiso de contabilizar, **cuando** registra información
contable válida, **entonces** el sistema conserva los datos, respaldos y
trazabilidad sin perder el contexto de moneda.

### CA-04: Creación De Trámite

**Dado** un conjunto válido de facturas o retenciones de una sociedad, **cuando**
Tesorería crea un trámite, **entonces** los documentos quedan asociados al
trámite y disponibles para las etapas de aprobación correspondientes.

### CA-05: Aprobaciones

**Dado** un trámite en una etapa de aprobación, **cuando** un usuario autorizado
registra su decisión, **entonces** el sistema valida la etapa, conserva el actor,
la decisión y el motivo, y actualiza el workflow sin sustituir el estado
documental.

### CA-06: Pago

**Dado** un trámite aprobado, **cuando** se registra un pago, **entonces** cada
monto conserva factura y moneda y la acción queda trazable.

## Criterios De Aceptación De La Mejora Del Dashboard

| ID | Criterio | Evidencia disponible |
| --- | --- | --- |
| CAD-01 | La evolución mensual es visible en el Dashboard. | Implementación y prueba focalizada |
| CAD-02 | El selector permite alternar las monedas disponibles. | Implementación y revisión visual |
| CAD-03 | Los montos de diferentes monedas no se mezclan. | Helpers reutilizados y pruebas |
| CAD-04 | Los principales proveedores corresponden a la moneda seleccionada. | Implementación y revisión visual |
| CAD-05 | La distribución por estado es visible y legible. | Implementación y revisión visual |
| CAD-06 | Las visualizaciones respetan la sociedad seleccionada. | Hook y endpoint existentes |
| CAD-07 | Un error de carga produce un mensaje recuperable. | Manejo de error de la vista |
| CAD-08 | La ruta del Explorador continúa disponible. | Ruta preservada |
| CAD-09 | No se modificaron base de datos, permisos ni contratos HTTP. | Diferencia de código y arquitectura |
| CAD-10 | Pruebas focalizadas, lint y build resultan satisfactorios. | Registro de validación del 24 de julio |

## Priorización Y Dependencias

1. `RF-01` a `RF-24` y `RNF-01` a `RNF-14` forman la base de la entrega.
2. Los requisitos y criterios de este documento alimentan los casos de uso y el
   flujo de datos de `SCRUM-6`.
3. Los diagramas de actividad, clases, arquitectura y despliegue de `SCRUM-8`
   deben conservar estas reglas y distinguir arquitectura actual de objetivo.
4. Las pruebas de `SCRUM-10` deben cubrir como mínimo autenticación, permisos,
   sociedad, moneda, trazabilidad y la mejora del Dashboard.
5. Las capacidades `RF-25` a `RF-29` no bloquean la entrega y no deben
   presentarse como totalmente implementadas.

## Matriz De Trazabilidad Académica

| Necesidad | Requisitos | Actividad Jira | Evidencia principal |
| --- | --- | --- | --- |
| Definir acceso y actores | RF-01 a RF-05, RNF-01 a RNF-03 | SCRUM-5 | Requerimientos, permisos y auth |
| Gestionar documentos | RF-06 a RF-10, RNF-04 y RNF-06 | SCRUM-5 / SCRUM-6 | Endpoints, arquitectura y auditoría |
| Contabilizar y pagar | RF-11 a RF-16, RNF-05 y RNF-07 | SCRUM-5 / SCRUM-6 | Contabilización y trámites |
| Consultar indicadores | RF-17 a RF-24, RNF-09 y RNF-12 | SCRUM-16 / SCRUM-17 | Mejora y pruebas del Dashboard |
| Modelar el sistema | Todos los requisitos `Must` | SCRUM-6 / SCRUM-8 | Diagramas por elaborar |
| Verificar calidad | RNF-01 a RNF-15 | SCRUM-10 | Reporte de pruebas por elaborar |

## Definition Of Done De SCRUM-5

`SCRUM-5` puede considerarse terminado cuando:

1. los requisitos funcionales y no funcionales estén numerados;
2. cada requisito indique prioridad y estado real;
3. existan criterios de aceptación verificables para el flujo principal y la
   mejora seleccionada;
4. las capacidades parciales y futuras estén separadas de lo implementado;
5. exista trazabilidad hacia Jira, diagramas y pruebas;
6. José Sosa revise el contenido y registre observaciones o conformidad.

Los puntos 1 a 5 quedan cubiertos por esta versión. El punto 6 permanece
pendiente y corresponde a `SCRUM-7`.
