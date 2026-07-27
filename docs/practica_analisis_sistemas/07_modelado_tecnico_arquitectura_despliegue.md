# Modelado Técnico, Arquitectura Y Despliegue De SendaDocs

## Control Del Artefacto

- Proyecto: `SendaDocs`
- Curso: Análisis de Sistemas
- Responsable de elaboración: José Antonio Ramírez Calero
- Responsable de revisión académica: José Sosa
- Fecha de referencia: 27 de julio de 2026
- Incidencia relacionada: `SCRUM-8`
- Estado: versión base completa, pendiente de revisión por pares
- Diagramas editables: [FigJam de la práctica](https://www.figma.com/board/O9JU6rvEnyOmICeRJk7g3P)

## Criterio De Modelado

Este documento separa tres realidades:

1. **Flujo y arquitectura actuales:** verificables en el código y el esquema.
2. **Modelo conceptual:** simplifica entidades y responsabilidades para explicar
   el sistema; no afirma que cada elemento sea una clase JavaScript literal.
3. **Despliegue objetivo:** propuesta futura en Azure, todavía no implementada.

El modelo actual no utiliza una tabla canónica única `documentos`. Mantiene
tablas por tipo documental, almacenamiento de archivos en filesystem y rutas en
PostgreSQL. Esa decisión se conserva en los diagramas del estado actual.

## Diagrama De Actividad Del Flujo Principal

El flujo representa recepción, validación, contabilización, trámite,
aprobaciones, pago, trazabilidad y consulta de resultados.

```mermaid
flowchart LR
  Inicio(["Inicio"])
  Recibir["Recibir XML PDF y metadatos"]
  Validar{"¿Documento válido?"}
  Corregir["Registrar incidencia o corregir entrada"]
  Identificar["Identificar tipo sociedad proveedor y moneda"]
  Guardar["Guardar registro y rutas de archivos"]
  Factura{"¿Es factura?"}
  Consultar["Consultar documento"]
  Contabilizar["Registrar contabilización y respaldos"]
  Tramitar{"¿Requiere trámite de pago?"}
  Crear["Crear trámite y asociar documentos"]
  Aprobar["Ejecutar aprobaciones por etapa"]
  Aprobado{"¿Trámite aprobado?"}
  Devolver["Devolver excluir o reenviar con motivo"]
  Pagar["Registrar retenciones y pagos"]
  Trazar["Guardar historial auditoría y estados"]
  Reportar["Actualizar Dashboard y reportes por sociedad y moneda"]
  Fin(["Fin"])

  Inicio --> Recibir
  Recibir --> Validar
  Validar -->|"No"| Corregir
  Corregir --> Recibir
  Validar -->|"Sí"| Identificar
  Identificar --> Guardar
  Guardar --> Factura
  Factura -->|"No"| Consultar
  Consultar --> Trazar
  Factura -->|"Sí"| Contabilizar
  Contabilizar --> Tramitar
  Tramitar -->|"No"| Trazar
  Tramitar -->|"Sí"| Crear
  Crear --> Aprobar
  Aprobar --> Aprobado
  Aprobado -->|"No"| Devolver
  Devolver --> Aprobar
  Aprobado -->|"Sí"| Pagar
  Pagar --> Trazar
  Trazar --> Reportar
  Reportar --> Fin
```

### Reglas Del Flujo

- La validación precede la persistencia.
- La sociedad, el proveedor y la moneda acompañan el documento.
- Solo las facturas ingresan al flujo contable descrito.
- Un trámite puede contener varias facturas o retenciones.
- Cada aprobación depende de etapa y permiso.
- Una devolución no borra las decisiones anteriores.
- El pago no sustituye el estado documental.
- Dashboard y reportes agregan información por sociedad y moneda.

## Diagrama De Clases Conceptual

Este diagrama explica el núcleo lógico del dominio. No introduce una clase o
tabla canónica `Documento`; `Factura` se mantiene como entidad concreta porque
así funciona el sistema vigente.

```mermaid
classDiagram
  class Rol {
    +int id
    +string codigo
    +string nombre
  }

  class Permiso {
    +int id
    +string codigo
    +string descripcion
  }

  class Usuario {
    +int id
    +string email
    +boolean activo
    +autenticarse()
  }

  class Sociedad {
    +int id
    +string codigo
    +string nombre
  }

  class Proveedor {
    +int id
    +string identificacion
    +string nombre
  }

  class Factura {
    +int id
    +string moneda
    +decimal total
    +string estadoDocumental
    +consultarArchivos()
  }

  class Contabilizacion {
    +int id
    +date fechaDocumento
    +string centroCosto
    +string cuentaContable
    +guardar()
  }

  class TramitePago {
    +int id
    +string estado
    +crear()
    +cambiarEstado()
  }

  class TramiteDocumento {
    +int tramiteId
    +int facturaId
    +string estado
  }

  class Aprobacion {
    +int id
    +string etapa
    +string decision
    +string motivo
    +registrar()
  }

  class Pago {
    +int id
    +decimal monto
    +string moneda
    +date fecha
  }

  class Auditoria {
    +int id
    +string accion
    +string actor
    +datetime fecha
  }

  Rol "1" --> "*" Usuario : asigna
  Rol "*" --> "*" Permiso : habilita
  Usuario "*" --> "*" Sociedad : accede
  Sociedad "1" --> "*" Proveedor : registra
  Sociedad "1" --> "*" Factura : posee
  Proveedor "1" --> "*" Factura : emite
  Factura "1" --> "0..1" Contabilizacion : enriquece
  Sociedad "1" --> "*" TramitePago : gestiona
  TramitePago "1" *-- "*" TramiteDocumento : contiene
  Factura "1" --> "*" TramiteDocumento : participa
  TramiteDocumento "1" *-- "*" Aprobacion : requiere
  Usuario "1" --> "*" Aprobacion : decide
  Factura "1" --> "*" Pago : recibe
  TramitePago "1" --> "*" Pago : registra
  Factura "1" --> "*" Auditoria : genera
```

### Correspondencia Con La Implementación

| Clase conceptual | Implementación principal |
| --- | --- |
| Rol y Permiso | `roles`, `permisos`, `roles_permisos` |
| Usuario y Sociedad | `usuarios`, `sociedades`, `usuarios_sociedades` |
| Proveedor | `proveedores` y su historial |
| Factura | `facturas` y archivos relacionados |
| Contabilización | `facturas_contabilizacion` y respaldos |
| Trámite de pago | `tramites_pago` |
| TrámiteDocumento | `tramites_pago_documentos` |
| Aprobación | `tramites_pago_documentos_aprobadores` e historial |
| Pago | `facturas_pagos` y retenciones |
| Auditoría | auditoría, comentarios, versiones e historiales de estado |

## Modelo Estructural De Entidades

El FigJam contiene una versión ER editable de este modelo. Se utiliza como
complemento del diagrama de clases para mostrar claves y relaciones persistidas.

```mermaid
erDiagram
  ROLES ||--o{ USUARIOS : "asigna"
  ROLES ||--o{ ROLES_PERMISOS : "contiene"
  PERMISOS ||--o{ ROLES_PERMISOS : "habilita"
  USUARIOS ||--o{ USUARIOS_SOCIEDADES : "accede"
  SOCIEDADES ||--o{ USUARIOS_SOCIEDADES : "limita"
  SOCIEDADES ||--o{ FACTURAS : "posee"
  SOCIEDADES ||--o{ PROVEEDORES : "registra"
  PROVEEDORES ||--o{ FACTURAS : "emite"
  FACTURAS ||--o| FACTURAS_CONTABILIZACION : "enriquece"
  SOCIEDADES ||--o{ TRAMITES_PAGO : "gestiona"
  TRAMITES_PAGO ||--|{ TRAMITES_DOCUMENTOS : "incluye"
  FACTURAS ||--o{ TRAMITES_DOCUMENTOS : "participa"
  TRAMITES_DOCUMENTOS ||--o{ TRAMITES_APROBADORES : "requiere"
  USUARIOS ||--o{ TRAMITES_APROBADORES : "decide"
  TRAMITES_PAGO ||--o{ FACTURAS_PAGOS : "registra"
  FACTURAS ||--o{ FACTURAS_PAGOS : "recibe"
  FACTURAS ||--o{ AUDITORIA : "genera"
```

## Arquitectura Actual

### Vista General

```mermaid
flowchart LR
  subgraph client["Cliente"]
    Web["Aplicación web React y Vite"]
  end

  subgraph gateway["Entrada y seguridad"]
    Api["API Express"]
    Mid["CORS JWT permisos y sociedad"]
  end

  subgraph service["Servicios de aplicación"]
    Auth["Autenticación y usuarios"]
    Docs["Documentos y contabilización"]
    Flow["Trámites aprobaciones y pagos"]
    Dash["Dashboard reportes y exportaciones"]
    Trace["Auditoría estados comentarios y versiones"]
  end

  subgraph datastore["Persistencia actual"]
    Pg[("PostgreSQL")]
    Files[("Filesystem de documentos")]
  end

  subgraph async["Procesamiento auxiliar"]
    Import["Importadores y watcher"]
  end

  subgraph external["Fuentes externas"]
    Mail["Correo y archivos fiscales"]
    Tax["Mensajes de Hacienda"]
  end

  Web -->|"HTTPS y JSON"| Api
  Api --> Mid
  Mid --> Auth
  Mid --> Docs
  Mid --> Flow
  Mid --> Dash
  Mid --> Trace
  Docs --> Flow
  Docs --> Trace
  Flow --> Trace
  Auth --> Pg
  Docs --> Pg
  Docs --> Files
  Flow --> Pg
  Dash --> Pg
  Trace --> Pg
  Import -.->|"crea documentos"| Docs
  Docs -.->|"solicita procesamiento"| Import
  Import -.->|"lee entradas"| Mail
  Import -.->|"asocia respuestas"| Tax
```

### Responsabilidades Por Capa

| Capa | Responsabilidad | Evidencia |
| --- | --- | --- |
| Frontend | Navegación, vistas, formularios y estado de interfaz | React, Vite y rutas lazy |
| Routes | Contratos HTTP, middleware y permisos | `backend/routes/` y `backend/app.js` |
| Services / use cases | Orquestación y reglas de negocio | `backend/services/` |
| Domain | Estados, permisos e invariantes | `backend/domain/` |
| Repositories | SQL y acceso a PostgreSQL | `backend/repositories/` |
| DB | Conexión, schema y migraciones | `backend/db/` |
| Filesystem | XML, PDF y respaldos | rutas persistidas en DB |

### Invariantes Arquitectónicas

1. El cliente nunca accede directamente a PostgreSQL o al filesystem.
2. Las rutas privadas aplican JWT, permisos y alcance de sociedad.
3. Los casos de uso median las operaciones de negocio sensibles.
4. Los repositorios concentran SQL.
5. Los montos se agregan por moneda.
6. Los estados documentales y del workflow permanecen separados.
7. Los cambios multi-tabla sensibles utilizan transacciones cuando corresponde.

## Despliegue Actual

El despliegue vigente es un entorno local de desarrollo y pruebas. Puede
utilizar perfiles separados de preproducción local, pero no constituye
producción formal.

```mermaid
flowchart LR
  User["Usuario de prueba"]
  Browser["Navegador"]
  Front["Vite dev server o preview local"]
  Back["Proceso Node y Express"]
  Pg[("PostgreSQL local")]
  Files[("documentos archivos y runtime local")]
  Import["Scripts importadores y watcher"]
  Mail["Buzón y archivos de entrada"]

  User --> Browser
  Browser --> Front
  Front -->|"API local"| Back
  Back --> Pg
  Back --> Files
  Mail --> Import
  Import --> Back
  Import --> Files
```

### Límites Del Despliegue Actual

- un único equipo puede concentrar frontend, backend, base y archivos;
- no hay alta disponibilidad;
- no hay balanceador ni dominio productivo;
- el monitoreo es local;
- los respaldos y la recuperación dependen de los runbooks existentes;
- las mediciones de rendimiento no representan tráfico productivo.

## Despliegue Objetivo En Azure

> **Propuesta futura no implementada.** Este diagrama no describe el runtime
> actual ni implica que los servicios estén contratados.

```mermaid
flowchart LR
  Label["PROPUESTA FUTURA NO IMPLEMENTADA"]
  User["Navegador del usuario"]
  Edge["HTTPS dominio y protección perimetral"]
  Front["Frontend React en servicio web administrado"]
  Api["Backend Node y Express en App Service"]
  Worker["Worker de ingesta programado"]
  Pg[("Azure Database for PostgreSQL")]
  Blob[("Azure Blob Storage")]
  Vault["Azure Key Vault"]
  Monitor["Azure Monitor y Application Insights"]
  Mail["Buzón de correo"]
  Backup[("Backups y retención")]

  Label -.-> Edge
  User -->|"HTTPS"| Edge
  Edge --> Front
  Front -->|"API JSON"| Api
  Api --> Pg
  Api --> Blob
  Api --> Vault
  Api --> Monitor
  Worker --> Pg
  Worker --> Blob
  Worker --> Vault
  Worker --> Monitor
  Mail --> Worker
  Pg --> Backup
  Blob --> Backup
```

### Decisiones Pendientes Antes De Implementarlo

- región, residencia y clasificación de datos;
- servicio exacto para frontend;
- red privada y reglas de acceso a PostgreSQL;
- estrategia de migración desde filesystem a Blob Storage;
- autenticación y rotación de secretos;
- recuperación, RPO y RTO;
- costos, alertas y límites de consumo;
- observabilidad y retención de logs;
- pruebas de carga y seguridad;
- proceso de despliegue y rollback.

## Trazabilidad

| Artefacto | Requisitos principales | Jira |
| --- | --- | --- |
| Actividad | RF-06 a RF-23; RNF-05 a RNF-07 | SCRUM-8 |
| Clases conceptuales | RF-03 a RF-16; RNF-11 | SCRUM-8 |
| Arquitectura actual | RNF-01 a RNF-14 | SCRUM-8 |
| Despliegue actual y objetivo | RNF-13, RNF-14, RNF-15 | SCRUM-8 |
| Verificación técnica | RNF-10 a RNF-12 | SCRUM-10 |

## Validaciones De Consistencia

1. El modelo fue contrastado con `backend/app.js`, `frontend/src/App.jsx`,
   `backend/domain/`, `backend/services/`, `backend/repositories/` y el schema
   canónico.
2. El diagrama actual conserva PostgreSQL y filesystem.
3. No se inventa una tabla canónica `documentos`.
4. El cliente atraviesa API, middleware y casos de uso antes de persistir.
5. Los diagramas mantienen sociedad, permisos y moneda como reglas
   transversales.
6. Azure está rotulado como propuesta.
7. Las cuatro vistas editables se encuentran en el FigJam de la práctica.

## Definition Of Done De SCRUM-8

`SCRUM-8` puede considerarse terminado cuando:

1. exista un diagrama de actividad del flujo principal;
2. exista un diagrama de clases conceptual alineado al modelo vigente;
3. exista una arquitectura actual por capas y persistencia;
4. el despliegue actual se diferencie del despliegue objetivo;
5. Azure esté rotulado como propuesta no implementada;
6. existan versiones editables de los diagramas soportados;
7. José Sosa revise el contenido y registre observaciones o conformidad.

Los puntos 1 a 6 quedan cubiertos por esta versión. El punto 7 permanece
pendiente de revisión por pares.
