# Casos De Uso Y Flujo De Datos De SendaDocs

## Control Del Artefacto

- Proyecto: `SendaDocs`
- Curso: Análisis de Sistemas
- Responsable de elaboración: José Antonio Ramírez Calero
- Responsable de revisión académica: José Sosa
- Fecha de referencia: 27 de julio de 2026
- Incidencia relacionada: `SCRUM-6`
- Requisitos de entrada: `SCRUM-5`
- Estado: versión base completa, pendiente de revisión por pares
- Versión editable: [FigJam de casos de uso y flujos de datos](https://www.figma.com/board/O9JU6rvEnyOmICeRJk7g3P)

## Alcance Del Modelado

Los diagramas representan el sistema vigente y el flujo principal seleccionado
para la práctica: recepción de factura, contabilización, trámite, aprobaciones,
pago y consulta de resultados. Azure, MFA, firma digital certificada y la
eliminación del Explorador no se muestran como capacidades implementadas.

La autorización por permisos y sociedades aplica a todos los casos de uso
privados, aunque no se repita en cada relación del diagrama.

## Actores

| Actor | Responsabilidad dentro del sistema |
| --- | --- |
| Administrador | Configura usuarios, roles, permisos y sociedades. |
| Contabilidad | Consulta documentos y registra información contable y respaldos. |
| Tesorería | Crea y gestiona trámites, retenciones y pagos. |
| Gerencias aprobadoras | Aprueban, devuelven u observan documentos según su etapa. |
| Auditor | Consulta historial, estados, versiones y acciones. |
| Usuario operativo o gerencial | Consulta Dashboard, indicadores y exportaciones. |

## Diagrama De Casos De Uso

```mermaid
flowchart LR
  Admin["Administrador"]
  Conta["Contabilidad"]
  Teso["Tesorería"]
  Geren["Gerencias aprobadoras"]
  Audit["Auditor"]
  Oper["Usuario operativo o gerencial"]

  subgraph Sistema["SendaDocs"]
    UC1(["Autenticarse"])
    UC2(["Administrar usuarios roles y sociedades"])
    UC3(["Consultar documentos y archivos"])
    UC4(["Registrar contabilización y respaldos"])
    UC5(["Crear y gestionar trámite de pago"])
    UC6(["Aprobar o devolver documentos"])
    UC7(["Registrar retenciones y pagos"])
    UC8(["Consultar auditoría e historial"])
    UC9(["Consultar Dashboard por sociedad y moneda"])
    UC10(["Exportar información operativa"])
  end

  Admin --> UC1
  Admin --> UC2
  Admin --> UC3
  Conta --> UC1
  Conta --> UC3
  Conta --> UC4
  Teso --> UC1
  Teso --> UC3
  Teso --> UC5
  Teso --> UC7
  Geren --> UC1
  Geren --> UC6
  Audit --> UC1
  Audit --> UC8
  Oper --> UC1
  Oper --> UC9
  Oper --> UC10
  UC5 -->|"incluye"| UC3
  UC6 -->|"actualiza workflow"| UC5
  UC7 -->|"cierra etapas"| UC5
```

## Catálogo De Casos De Uso

### CU-01: Autenticarse

- Actor principal: cualquier usuario activo.
- Precondición: el usuario existe, está activo y posee credenciales válidas.
- Flujo principal:
  1. El usuario ingresa correo y contraseña.
  2. El backend valida las credenciales.
  3. El sistema entrega una sesión JWT y los datos del usuario.
  4. La interfaz habilita únicamente los módulos autorizados.
- Alternativas:
  - credenciales incorrectas;
  - usuario inactivo;
  - instalación limpia que requiere crear el primer administrador.
- Postcondición: sesión autenticada con rol, permisos y sociedades aplicables.
- Requisitos: `RF-01`, `RF-02`, `RF-05`, `RNF-01`, `RNF-03`.

### CU-02: Administrar Usuarios, Roles Y Sociedades

- Actor principal: administrador.
- Precondición: sesión con `USUARIOS_ADMINISTRAR` o acceso total.
- Flujo principal:
  1. El administrador crea o actualiza un usuario.
  2. Asigna un rol vigente.
  3. Asigna las sociedades que el usuario puede consultar.
  4. El sistema conserva la configuración.
- Reglas:
  - el código del rol no cambia después de su creación;
  - el rol administrador conserva los permisos mínimos obligatorios;
  - los permisos se aplican al rol completo, no por excepción individual.
- Requisitos: `RF-03`, `RF-04`, `RF-05`, `RNF-02`.

### CU-03: Consultar Documentos Y Archivos

- Actor principal: contabilidad, tesorería, administrador u otro usuario con
  permiso documental.
- Precondición: sesión válida, permiso y sociedad accesible.
- Flujo principal:
  1. El usuario filtra o selecciona documentos.
  2. El sistema consulta facturas, notas de crédito, tiquetes o mensajes.
  3. El usuario abre detalle, XML, PDF o archivos relacionados.
  4. El sistema resuelve el archivo dentro del almacenamiento autorizado.
- Alternativas:
  - documento inexistente;
  - permiso insuficiente;
  - archivo ausente o no accesible.
- Requisitos: `RF-06` a `RF-10`, `RNF-02`, `RNF-04`.

### CU-04: Registrar Contabilización Y Respaldos

- Actor principal: contabilidad.
- Precondición: factura accesible y permiso `DOCUMENTOS_CONTABILIZAR`.
- Flujo principal:
  1. El usuario consulta la factura.
  2. Completa fechas y asociaciones contables.
  3. Agrega respaldos o retenciones cuando corresponda.
  4. Guarda como borrador, marca en revisión o finaliza.
  5. El sistema conserva datos e historial.
- Reglas:
  - la moneda original permanece identificada;
  - proveedor, orden de compra y centro de costo deben corresponder al contexto
    operativo;
  - los respaldos no exponen rutas físicas al cliente.
- Requisitos: `RF-11`, `RF-15`, `RNF-04` a `RNF-07`.

### CU-05: Crear Y Gestionar Trámite De Pago

- Actor principal: tesorería.
- Precondición: permiso `DOCUMENTOS_TRAMITAR_PAGO` y documentos de una sociedad
  accesible.
- Flujo principal:
  1. Tesorería selecciona facturas o retenciones.
  2. Crea el trámite.
  3. El sistema asocia documentos y aprobadores.
  4. El trámite avanza por las etapas configuradas.
  5. Las devoluciones, exclusiones y reenvíos quedan registrados.
- Alternativas:
  - no se seleccionan documentos;
  - se intenta mezclar un documento no elegible;
  - una etapa requiere corrección.
- Requisitos: `RF-12`, `RF-14`, `RF-16`, `RNF-05` a `RNF-07`.

### CU-06: Aprobar O Devolver Documentos

- Actor principal: gerencia, gerencia contable o gerencia financiera.
- Precondición: el trámite está en la etapa correspondiente y el actor posee el
  permiso requerido.
- Flujo principal:
  1. El actor consulta el trámite y sus documentos.
  2. Revisa la evidencia.
  3. Registra aprobación, devolución u observación.
  4. El sistema valida la etapa y actualiza el workflow.
  5. La decisión queda en el historial.
- Requisitos: `RF-13`, `RNF-01`, `RNF-02`, `RNF-06`, `RNF-07`.

### CU-07: Registrar Retenciones Y Pagos

- Actor principal: tesorería.
- Precondición: trámite elegible y permiso vigente.
- Flujo principal:
  1. El usuario selecciona el documento.
  2. Registra monto, moneda, fecha y observaciones.
  3. El sistema valida que el monto corresponda al documento.
  4. Actualiza el workflow y conserva la trazabilidad.
- Regla crítica: nunca se agregan montos `CRC` y `USD` sin conversión explícita.
- Requisitos: `RF-15`, `RNF-05`, `RNF-06`.

### CU-08: Consultar Auditoría E Historial

- Actor principal: auditor o administrador autorizado.
- Precondición: permiso `AUDITORIA_VER` y sociedad accesible.
- Flujo principal:
  1. El actor selecciona un documento.
  2. Consulta comentarios, versiones, estados o auditoría.
  3. El sistema presenta actor, momento, acción y detalles disponibles.
- Requisitos: `RF-09`, `RF-10`, `RNF-06`.

### CU-09: Consultar Dashboard Por Sociedad Y Moneda

- Actor principal: usuario operativo o gerencial.
- Precondición: permiso de Dashboard y sociedad seleccionada.
- Flujo principal:
  1. El usuario abre el Dashboard.
  2. El sistema carga estadísticas, actividad y documentos recientes.
  3. Carga evolución mensual, proveedores pendientes y distribución por estado.
  4. El usuario cambia de moneda cuando existen varias.
  5. Las visualizaciones se actualizan sin mezclar montos.
- Alternativa: un error de gráficos muestra un mensaje recuperable.
- Requisitos: `RF-17` a `RF-23`, `RNF-05`, `RNF-09`, `RNF-12`.

### CU-10: Exportar Información Operativa

- Actor principal: usuario operativo autorizado.
- Precondición: datos visibles para la sociedad seleccionada.
- Flujo principal:
  1. El usuario aplica filtros.
  2. Solicita la exportación.
  3. El sistema genera un archivo Excel.
  4. El archivo conserva moneda y contexto de los registros.
- Requisitos: `RF-24`, `RNF-02`, `RNF-05`.

## Diagrama De Contexto

```mermaid
flowchart LR
  Correo["Correo y archivos fiscales"]
  Usuario["Usuarios autorizados"]
  Hacienda["Hacienda"]
  ERP["ERP y fuentes operativas"]
  Sistema(["SendaDocs"])
  Gerencia["Gerencias y auditoría"]

  Correo -->|"XML PDF y metadatos"| Sistema
  Hacienda -->|"mensajes de aceptación"| Sistema
  ERP -->|"proveedores centros de costo y órdenes"| Sistema
  Usuario -->|"consultas datos contables y decisiones"| Sistema
  Sistema -->|"documentos trámites reportes y alertas"| Usuario
  Sistema -->|"indicadores trazabilidad y evidencias"| Gerencia
  Gerencia -->|"aprobaciones y observaciones"| Sistema
```

## Flujo De Datos Nivel 1

```mermaid
flowchart LR
  Entrada["Correo archivos y usuario"]
  Usuario["Usuarios autorizados"]
  P1(["1. Ingresar y clasificar documentos"])
  P2(["2. Consultar y contabilizar factura"])
  P3(["3. Crear y aprobar trámite de pago"])
  P4(["4. Registrar pago y trazabilidad"])
  P5(["5. Generar Dashboard y reportes"])
  D1[("D1 Documentos fiscales y archivos")]
  D2[("D2 Datos contables y catálogos")]
  D3[("D3 Trámites aprobaciones y pagos")]
  D4[("D4 Auditoría estados y versiones")]

  Entrada -->|"XML PDF y metadatos"| P1
  P1 -->|"documento clasificado y rutas"| D1
  D1 -->|"factura y archivos"| P2
  Usuario -->|"datos contables y respaldos"| P2
  P2 -->|"contabilización"| D2
  D1 -->|"documentos seleccionados"| P3
  D2 -->|"proveedor centro de costo y orden"| P3
  Usuario -->|"decisiones por etapa"| P3
  P3 -->|"trámite y aprobaciones"| D3
  D3 -->|"trámite aprobado"| P4
  Usuario -->|"retención y pago"| P4
  P4 -->|"pago y estado del workflow"| D3
  P1 -->|"evento de ingreso"| D4
  P2 -->|"cambio contable"| D4
  P3 -->|"decisiones"| D4
  P4 -->|"evento de pago"| D4
  D1 -->|"documentos por sociedad y moneda"| P5
  D3 -->|"estados y saldos"| P5
  P5 -->|"indicadores y reportes"| Usuario
```

## Diccionario De Flujos Y Almacenes

| Elemento | Contenido principal |
| --- | --- |
| D1 | Facturas, notas de crédito, tiquetes, mensajes, rutas y metadatos. |
| D2 | Contabilización, proveedores, centros de costo, órdenes y tablas de pago. |
| D3 | Trámites, documentos asociados, aprobaciones, retenciones, carátulas y pagos. |
| D4 | Auditoría, comentarios, versiones e historiales de estado. |
| XML, PDF y metadatos | Archivos y datos de identificación del documento fiscal. |
| Datos contables y respaldos | Fechas, asociaciones, notas y evidencia contable. |
| Decisiones por etapa | Actor, etapa, decisión, motivo y momento. |
| Indicadores y reportes | Agregados por sociedad, estado, proveedor y moneda. |

## Validaciones De Consistencia

1. Los actores corresponden a los roles y permisos vigentes.
2. El flujo separa almacenamiento documental, contabilización, workflow y
   auditoría.
3. Los montos mantienen contexto de moneda.
4. Ningún actor accede directamente a los almacenes.
5. El pago depende de un trámite y de sus etapas.
6. Los diagramas no presentan Azure ni capacidades futuras como estado actual.
7. Los casos de uso trazan hacia los requisitos de `SCRUM-5`.

## Definition Of Done De SCRUM-6

`SCRUM-6` puede considerarse terminado cuando:

1. exista un diagrama de casos de uso con actores y alcance;
2. los casos principales tengan precondiciones, flujo, alternativas,
   postcondiciones o reglas y trazabilidad;
3. exista un diagrama de contexto;
4. exista un flujo de datos de nivel 1 con procesos, flujos y almacenes;
5. los diagramas estén disponibles en formato editable;
6. José Sosa revise el contenido y registre observaciones o conformidad.

Los puntos 1 a 5 quedan cubiertos por esta versión. El punto 6 permanece
pendiente y corresponde a `SCRUM-7`.
