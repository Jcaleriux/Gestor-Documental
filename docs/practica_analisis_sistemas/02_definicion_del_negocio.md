# Definición Del Negocio

## Identificación Del Proyecto

`SendaDocs` es un sistema interno de gestión documental y operativa para un grupo empresarial multisociedad dedicado principalmente a la construcción, el desarrollo inmobiliario y servicios relacionados.

El nombre de la organización, sus sociedades, proveedores, colaboradores, correos y demás datos identificables se omiten o sustituyen por datos ficticios para proteger la información operativa.

## Situación Anterior

Antes de SendaDocs, la organización combinaba varios medios para gestionar las facturas y sus documentos relacionados:

- recepción mediante correo electrónico;
- carpetas compartidas;
- documentos físicos;
- hojas de cálculo;
- una plataforma documental previa.

La plataforma previa capturaba las facturas recibidas por correo y permitía consultar sus archivos PDF y generar un reporte en Excel. Sin embargo, su alcance terminaba en la disponibilidad del documento y no cubría el proceso empresarial posterior.

Además, la captura no siempre era confiable. En algunas ocasiones las facturas llegaban correctamente al correo, pero no aparecían en la plataforma debido a incidentes relacionados con servicios en la nube o actualizaciones que afectaban el flujo de procesamiento.

## Problema Del Negocio

La organización necesitaba administrar no solo la existencia de las facturas, sino también su recorrido desde la recepción hasta el pago. La solución anterior no incorporaba:

- flujo de trámites de pago;
- autorizaciones y aprobaciones;
- trazabilidad completa de las acciones;
- comentarios y seguimiento colaborativo;
- bitácoras de auditoría;
- visibilidad clara de responsables y estados;
- control integral por sociedad;
- seguimiento operativo hasta la ejecución del pago.

Esta fragmentación producía dificultades para localizar información, pérdida de trazabilidad, retrasos en aprobaciones y pagos, riesgo de duplicidad documental y dependencia de controles manuales.

También existía el riesgo de que una factura recibida quedara fuera de la plataforma sin una alerta o mecanismo suficiente de seguimiento, lo cual obligaba a comparar manualmente el correo con los documentos procesados.

## Solución Propuesta

SendaDocs centraliza los documentos de compra y su ciclo de vida operativo. El sistema permite relacionar el documento fiscal con el trámite de pago, las autorizaciones, los comentarios, los archivos adjuntos, los responsables y la evidencia de auditoría.

El flujo principal utilizado como hilo conductor de la práctica es:

1. recepción de la factura mediante integración con correo o carga manual;
2. registro y validación del documento;
3. revisión y contabilización;
4. creación o incorporación al trámite de pago;
5. revisión y aprobación por los responsables;
6. preparación y ejecución del pago;
7. conservación del historial y la evidencia de cada acción.

SendaDocs también contempla notas de crédito, tiquetes electrónicos, reservas, órdenes de compra, reportes operativos y control de acceso por roles y sociedades.

## Usuarios Y Partes Interesadas

Los usuarios internos considerados inicialmente son:

- personal de contabilidad;
- personal de tesorería;
- ingenieros o responsables asignados a sociedades;
- gerencias y aprobadores;
- personal de proveeduría;
- asistencia y soporte operativo;
- administración del sistema.

En el alcance actual no existen usuarios externos. Los proveedores son partes interesadas indirectas: no utilizan SendaDocs, pero se benefician de una mejor trazabilidad y seguimiento de sus documentos y pagos.

Se contempla como iniciativa futura un módulo de cotizaciones que podría conceder acceso controlado a participantes externos. Este módulo no forma parte del alcance actual ni se presentará como funcionalidad implementada.

La población actual verificada es de 17 usuarios activos. Para efectos de planificación y crecimiento se proyectan 30 incorporaciones, para una población objetivo de 47 usuarios.

## Clientes Del Sistema

El cliente organizacional es el grupo empresarial multisociedad que necesita controlar sus documentos de compra y procesos de pago.

Dentro de la organización pueden distinguirse:

- clientes operativos: contabilidad, tesorería, proveeduría y asistencia;
- clientes de control: gerencias, responsables de sociedades y aprobadores;
- clientes administrativos: soporte y administración del sistema;
- partes interesadas indirectas: proveedores, auditoría y dirección empresarial.

Todos los usuarios del alcance vigente pertenecen a la organización. El posible acceso de terceros se reserva para iniciativas futuras y requerirá un análisis específico de permisos, seguridad y segregación de datos.

## Propuesta De Valor

SendaDocs transforma una gestión centrada únicamente en archivos en una gestión centrada en el proceso y su evidencia. Su propuesta de valor consiste en permitir que una persona autorizada pueda conocer:

- qué documentos existen;
- a qué sociedad corresponden;
- cuál es su estado documental;
- en qué etapa del flujo de pago se encuentran;
- qué acciones están pendientes;
- quién puede o debe actuar;
- qué comentarios, decisiones y cambios se han registrado;
- qué riesgos operativos requieren atención.

## Objetivos Del Negocio

1. Centralizar los documentos y la información relacionada con su procesamiento.
2. Reducir la pérdida de trazabilidad entre recepción, aprobación y pago.
3. Disminuir retrasos provocados por controles manuales o responsabilidades poco claras.
4. Mantener evidencia auditable de acciones, comentarios y decisiones.
5. Ofrecer visibilidad operativa por sociedad, rol, estado y moneda.
6. Facilitar el seguimiento de excepciones, documentos pendientes y riesgos operativos.
7. Preparar el producto para un crecimiento controlado de usuarios y sociedades.

## Alcance Actual

SendaDocs es un prototipo funcional utilizado en un entorno controlado de desarrollo y pruebas. No existe todavía un despliegue formal de producción.

La aplicación cuenta con frontend, backend, base de datos PostgreSQL y almacenamiento local de documentos. Azure corresponde al destino futuro previsto para una infraestructura formal, por lo que se documentará como arquitectura objetivo y no como implementación actual.

## Diferenciación Frente A La Plataforma Anterior

| Capacidad | Plataforma anterior | SendaDocs |
| --- | --- | --- |
| Captura de facturas desde correo | Sí, con omisiones ocasionales | Sí, mediante integración configurada |
| Carga manual de facturas | No confirmada como mecanismo principal | Sí |
| Consulta de archivos PDF | Sí | Sí |
| Reporte en Excel | Sí | Sí, junto con reportes operativos adicionales |
| Flujo de trámite de pago | No | Sí |
| Aprobaciones y autorizaciones | No | Sí |
| Comentarios y seguimiento | No | Sí |
| Auditoría y trazabilidad | No | Sí |
| Control por roles y sociedades | Limitado o no integrado al proceso | Sí |
| Seguimiento hasta el pago | No | Sí |
| Dashboard y análisis operativo | Limitado | Sí |
| Seguimiento ante fallos de captura | Insuficiente | Mediante controles operativos y carga manual |

La comparación describe diferencias funcionales generales. No se identificará públicamente el nombre de la plataforma anterior ni se divulgarán detalles contractuales o técnicos de terceros.
