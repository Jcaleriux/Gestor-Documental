# Mejora Funcional - Gráficos Documentales En El Dashboard

## Estado

Implementada y validada localmente el 24 de julio de 2026.

## Contexto

El Explorador de documentos concentraba tres visualizaciones útiles:

- evolución mensual de documentos;
- principales proveedores por saldo pendiente;
- distribución documental por estado.

Sin embargo, el valor principal de estas visualizaciones es ejecutivo y operativo. El Dashboard es el punto natural para consultar tendencias y decidir dónde actuar, mientras que la pantalla completa del Explorador presenta una utilidad limitada como módulo independiente.

## Historia De Usuario

Como usuario operativo o gerencial de SendaDocs, quiero consultar en el Dashboard la evolución mensual, los principales proveedores y la distribución de documentos por estado y moneda, para comprender la situación documental de la sociedad seleccionada sin entrar a una pantalla adicional.

## Criterios De Aceptación

1. El Dashboard muestra la evolución mensual de documentos.
2. El usuario puede alternar la moneda cuando existen varias divisas.
3. Los montos de monedas diferentes nunca se mezclan.
4. El Dashboard muestra los principales proveedores de la moneda seleccionada.
5. El Dashboard muestra la distribución de documentos por estado.
6. Las visualizaciones respetan la sociedad seleccionada.
7. Un fallo al cargar los gráficos muestra un mensaje recuperable.
8. La ruta del Explorador continúa disponible durante la transición.
9. No se modifican base de datos, permisos ni contratos HTTP.
10. La aplicación mantiene build y lint correctos.

## Decisión Técnica

La mejora reutiliza:

- el hook `useExploradorDocumentos`;
- el endpoint vigente `GET /api/explorador/documentos`;
- el componente `ExploradorResumen`;
- los helpers de moneda y serie mensual existentes.

El Dashboard solicita únicamente una fila documental porque usa el resumen agregado del endpoint. No se creó un endpoint nuevo ni se amplió el contrato actual.

Las tablas redundantes de proveedores y estados dejaron de mostrarse en el Dashboard y fueron sustituidas por las visualizaciones consolidadas. Los componentes anteriores se conservaron para evitar una limpieza amplia dentro del mismo cambio.

## Archivos Modificados

- `frontend/src/components/Dashboard.jsx`
- `frontend/src/styles/dashboard.css`

## Validación Ejecutada

### Revalidación Del 27 De Julio De 2026

- 10 pruebas focalizadas aprobadas, 0 fallidas.
- ESLint ejecutado directamente sobre el frontend: aprobado sin errores.
- Build de producción con Vite: aprobado, 315 módulos transformados.
- Se mantiene la advertencia conocida del chunk grande de `exceljs`; no bloquea
  el build ni fue introducida por esta mejora.

### Pruebas Focalizadas

- `useDashboard.test.js`: 4 pruebas aprobadas.
- `exploradorDocumentosView.test.js`: 2 pruebas aprobadas.
- `dashboardViewModel.test.js`: 4 pruebas aprobadas.
- Total focalizado: 10 pruebas aprobadas, 0 fallidas.

### Validación General

- ESLint: aprobado sin errores.
- Build de producción con Vite: aprobado.
- Advertencia conocida: existe un chunk grande asociado a `exceljs`; no fue introducido por esta mejora.

### Revisión Visual

La revisión se realizó con una sesión local autenticada y una sociedad seleccionada.

Se comprobó:

- jerarquía visual correcta;
- gráficos visibles en modo oscuro;
- selector CRC/USD funcional;
- tarjetas sin superposición;
- barras mensuales legibles;
- proveedores y estados alineados;
- ausencia de errores en la consola del navegador.

Las capturas académicas deberán generarse posteriormente con datos anonimizados.

## Trabajo Futuro

La posible eliminación del Explorador de documentos se gestionará como un ítem independiente porque implica:

- retirar una ruta visible;
- modificar navegación;
- revisar permisos y enlaces;
- confirmar que ninguna función exclusiva siga siendo necesaria;
- comunicar la deprecación a los usuarios.
