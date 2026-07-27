# Gestor documental - Plataforma de automatización de proceso de tesoreria

Sistema web para gestion de facturas, procesamiento de XML, documentos y tramites de pago con control por sociedades, roles y permisos.

## Tabla de contenido

- [Resumen](#resumen)
- [Propiedad intelectual](#propiedad-intelectual)
- [Arquitectura](#arquitectura)
- [Estructura del repositorio](#estructura-del-repositorio)
- [Documentacion funcional](#documentacion-funcional)
- [Requisitos](#requisitos)
- [Inicio rapido](#inicio-rapido)
- [Configuracion inicial](#configuracion-inicial)
- [Variables de entorno](#variables-de-entorno)
- [Entorno para Codex](#entorno-para-codex)
- [Convenciones de idioma](#convenciones-de-idioma)
- [Principios transversales](#principios-transversales)
- [Scripts](#scripts)
- [API base](#api-base)
- [Pruebas](#pruebas)
- [Roadmap](#roadmap)

## Resumen

- Backend con API REST, autenticacion JWT y permisos por rol.
- Frontend React para operacion de facturas, tramites, proveedores y usuarios.
- Bootstrap de base de datos desde SQL canonico (`00_init.sql` + `seed.sql`) sin usuarios demo por defecto.
- Soporte de carga/lectura de documentos en filesystem con rutas normalizadas.

## Propiedad intelectual

Este repositorio corresponde a software propietario desarrollado por Jose Ramirez Calero.

- Copyright (c) 2026 Jose Ramirez Calero.
- Todos los derechos reservados.
- La publicacion en GitHub no concede permiso de uso, copia, modificacion, redistribucion ni explotacion comercial.

Revisar:

- `LICENSE`
- `COPYRIGHT.md`

Si alguien desea usar el software, reutilizar partes del codigo o solicitar una licencia, debe contar con autorizacion expresa por escrito del autor.

## Arquitectura

- Backend: Node.js + Express (`backend/`)
- Frontend: React + Vite (`frontend/`)
- DB: PostgreSQL (`backend/db/database/`)
- Auth: JWT (`/api/auth/login`, `/api/auth/me`)
- Proxy dev frontend: `/api` -> `http://localhost:3002`

## Estructura del repositorio

- `backend/`: rutas, servicios, repositorios, scripts y pruebas de API
- `frontend/`: aplicacion web y pruebas de UI/hooks
- `docs/`: catalogos y documentos de referencia del negocio
- `documentos/` y `facturas/`: almacenamiento local operativo (no versionado)

## Documentacion funcional

- `docs/README.md`: mapa de entrada para ubicar la documentacion del proyecto.
- `docs/requerimientos_vigentes.md`: resumen funcional vigente y alineado al sistema actual.
- `docs/historico/REQUERIMIENTOS.md`: levantamiento inicial conservado como referencia historica.
- `docs/arquitectura/`: alcance, estados, permisos y decisiones de arquitectura que complementan el estado actual.
- `docs/tecnica/README.md`: guia tecnica para desarrolladores, stack, capas, contratos, datos y validacion.
- `docs/operaciones/despliegue_checklist.md`: checklist manual de despliegue para staging/produccion.
- `docs/operaciones/release_readiness.md`: guia y evidencia base para evaluar readiness antes del primer release productivo.
- `docs/operaciones/runbook_backup_rollback.md`: runbook explicito de backup y rollback para releases y deployments productivos.
- `docs/operaciones/preproduccion_local.md`: receta para montar un entorno local casi-productivo en esta misma PC.
- `docs/operaciones/demo_guion_desarrollo.md`: guion sugerido para demo funcional usando el entorno de desarrollo.
- `docs/proceso_crecimiento_scrum.md`: guia para crecer SendaDocs con backlog, epics, deuda tecnica y Scrum ligero.
- `docs/producto/`: vision, goals, roadmap, backlog, epics, sprints y templates para gestionar el crecimiento del producto.
- `VERSION` y `CHANGELOG.md`: fuente base de version objetivo y notas de release del producto.

## Requisitos

- Node.js 20 o superior (recomendado)
- pnpm 11 via Corepack (recomendado)
- PostgreSQL 14 o superior (recomendado)

## Inicio rapido

1. Clonar el repositorio y entrar a la raiz.

2. Habilitar Corepack e instalar dependencias del workspace:

```bash
corepack enable
pnpm install
```

3. Copiar `backend/.env.example` a `backend/.env` y ajustar DB/JWT/CORS segun tu entorno.

5. Crear la base (si no existe):

```bash
psql -U postgres -f backend/db/database/01_create_db.sql
```

5. Inicializar schema y seed (destructivo sobre `public`):

```bash
pnpm --dir backend run db:reset
```

6. Levantar backend y frontend juntos desde la raiz:

```bash
pnpm dev
```

En Windows tambien se puede hacer doble clic en `iniciar.cmd`. Para detener ambos servicios, presionar `Ctrl+C`.

7. Abrir `http://localhost:5173`.

Para ingresar desde otra computadora en la misma red, usar la direccion `Network` que muestra el iniciador, por ejemplo `http://192.168.1.25:5173`. Si Windows lo solicita, permitir el acceso de Node.js en redes privadas.

## Configuracion inicial

El seed normal conserva catalogos base de permisos, roles y matriz `roles_permisos`, pero ya no crea usuarios demo por defecto.

En una base limpia, al abrir la app el frontend consulta `/api/onboarding/status`. Si no existen usuarios activos ni admin activo, muestra la pantalla de configuracion inicial para crear el primer usuario administrador. Ese usuario queda con rol `admin` y hereda `acceso_total`; despues la app redirige al login y se debe iniciar sesion con las credenciales creadas.

Para preparar una demo local repetible con usuarios conocidos, ejecutar de forma explicita:

```bash
pnpm --dir backend run db:seed:demo
```

Ese comando crea usuarios demo con password `SendaDocs2026!`. Usarlo solo en desarrollo o demos controladas.

## Variables de entorno

El backend carga `backend/.env` y `backend/.env.local` si existen. Para entornos separados tambien puede cargar un archivo explicito via `SENDADOCS_ENV_FILE`, por ejemplo `backend/.env.production.local`. Variables usadas por la app:

- `DB_HOST` o `PGHOST` (default dev: `localhost`)
- `DB_PORT` o `PGPORT` (default dev: `5432`)
- `DB_USER` o `PGUSER` (default dev: `postgres`)
- `DB_PASSWORD` o `PGPASSWORD` (default dev: `admin`)
- `DB_NAME` o `PGDATABASE` (default dev: `sendadocs_db`)
- `PG_BIN_DIR` (opcional, para ubicar `pg_dump` y `pg_restore` si PostgreSQL no esta en `PATH`)
- `SENDADOCS_RELEASE_VERSION` (opcional, override explicito de la version publicada)
- `SENDADOCS_RELEASE_COMMIT` (opcional, override explicito del commit publicado)
- `SENDADOCS_RELEASE_BRANCH` (opcional, override explicito de la rama publicada)
- `PORT` (default: `3002`)
- `JWT_SECRET` (default solo en dev/test: `dev-secret`; en `production` es obligatorio definirlo)
- `JWT_EXPIRES_IN` (default: `8h`)
- `BCRYPT_ROUNDS` (default: `12`)
- `CORS_ALLOWED_ORIGINS` (lista separada por comas; en `production` es obligatoria y no acepta `*`)
- `FACTURAS_BASE_DIR` (default: raiz del repo)
- `JSON_BODY_LIMIT` (default: `20mb`)
- `PERMISSIONS_CACHE_TTL_MS` (default: `60000`)
- `TABLAS_PAGO_MAX_FILE_MB` (default: `10`)
- `ORDENES_COMPRA_MAX_FILE_MB` (default: `10`)
- `RESERVAS_DOC_MAX_FILE_MB` (default: `15`)
- `WATCHER_SCAN_DEBOUNCE_MS` (default: `600`)
- `WATCHER_LATE_FILES_DELAY_MS` (default: `2000`)
- `WATCHER_AWF_STABILITY_MS` (default: `2000`)
- `WATCHER_AWF_POLL_MS` (default: `100`)

Nota de seguridad actual:

- El frontend mantiene el token JWT en `localStorage` para preservar compatibilidad con el flujo actual.
- `CORS_ALLOWED_ORIGINS` reduce la exposicion cross-origin, pero la migracion a cookies `HttpOnly/SameSite` queda como hardening futuro.

## Entorno para Codex

Para sesiones recurrentes con Codex o agentes similares:

- La guia operativa del repo vive en `AGENTS.md`.
- Hay un chequeo rapido de herramientas y convenciones en `scripts/setup-codex-env.ps1`.
- La guia detallada del entorno vive en `docs/codex_entorno.md`.

Ejemplo:

```powershell
.\scripts\setup-codex-env.ps1
```

Si quieres que el script agregue el repo a `git safe.directory`:

```powershell
.\scripts\setup-codex-env.ps1 -ConfigureGitSafeDirectory
```

## Convenciones de idioma

La consistencia objetivo del proyecto no es "traducir todo al ingles". La UI, los flujos operativos y la documentacion funcional siguen en espanol, mientras que el codigo usa ingles para la estructura tecnica y conserva en espanol los terminos de dominio que ya son canonicos en el negocio, por ejemplo `factura`, `tramite`, `sociedad` y `proveedor`.

La guia detallada vive en `docs/convenciones_idioma_codigo.md`. La regla practica para trabajo nuevo es: no mezclar sinonimos para el mismo concepto dentro del mismo modulo y no hacer renombrados masivos solo por traduccion si eso rompe contratos, migrations o legibilidad del dominio.

## Principios transversales

Las decisiones que deben mantenerse visibles durante todo el desarrollo viven en `docs/principios_transversales.md`.

Por ahora el principio operativo mas importante es `multicurrency-first`: no mezclar montos entre monedas, siempre mostrar la moneda junto al monto y modelar agregados financieros por divisa.

## Scripts

### Backend (`backend/package.json`)

- `npm run dev`: iniciar API
- `npm run preprod:setup`: preparar `.env.production.local` y runtime `runtime/preprod`
- `npm run preprod:start`: iniciar API usando `backend/.env.production.local`
- `npm run preprod:db:init`: bootstrap del schema en la DB preprod local
- `npm run preprod:db:check`: validar la DB del entorno preprod local
- `npm run preprod:db:migrate`: aplicar migraciones al entorno preprod local
- `npm run preprod:backup-plan`: plan de backup/rollback sobre el entorno preprod local
- `npm run preprod:readiness`: readiness report usando `backend/.env.production.local`
- `npm run preprod:smoke`: smoke checks de dominio sobre el entorno preprod local
- `npm run check:release`: chequeos de release de backend (sintaxis, bootstrap DB, migraciones versionadas)
- `npm run release:backup-plan`: helper no destructivo para preparar backup/rollback antes de un release
- `npm run release:readiness`: reporte de readiness productiva y evidencia exportable
- `npm run release:smoke`: smoke checks de dominio para el entorno actual
- `npm run test`: pruebas con Jest
- `npm run test:ci`: suite CI de backend (`runInBand`)
- `npm run db:init`: ejecutar schema si `public` esta vacio
- `npm run db:reset`: reconstruir schema desde cero
- `npm run db:seed:demo`: cargar usuarios demo opcionales para desarrollo/demo
- `npm run db:check`: validar estructura actual
- `npm run db:migrate`: aplicar migraciones versionadas pendientes
- `npm run db:migrate:status`: ver estado del tracking versionado
- `npm run importar`: importacion por XML
- `npm run watcher`: watcher de XML
- `npm run diagnostico`
- `npm run reporte-duplicados`
- `npm run reset-docs`

### Frontend (`frontend/package.json`)

- `npm run dev`: levantar Vite
- `npm run build`: build de produccion
- `npm run test`: suite completa de frontend en un solo proceso
- `npm run test:ci`: suite completa de frontend para CI en un solo proceso
- `npm run lint`: lint con ESLint
- `npm run preview`: previsualizar build
- `npm run preprod:preview`: servir el build local como ensayo de release en `127.0.0.1:4173`

## API base

- `GET /api/health`
- `GET /api/release-info`
- `GET /api/onboarding/status`
- `POST /api/onboarding/setup`
- `POST /api/auth/login`
- `GET /api/auth/me`
- `GET /api/usuarios`
- `GET /api/roles`
- `GET /api/permisos`
- `GET /api/dashboard/stats`
- `GET /api/facturas`
- `GET /api/notas-credito`
- `GET /api/tiquetes-electronicos`
- `GET /api/tramites-pago`

La mayoria de endpoints requieren `Authorization: Bearer <token>`.

## Pruebas

Backend:

```bash
cd backend
npm test
```

Frontend:

```bash
cd frontend
npm test
```

## Roadmap

- Expandir la validacion centralizada de entorno a scripts y casos operativos secundarios.
- Agregar smoke checks de release mas cercanos a dominio/negocio (facturas, reservas, ordenes de compra).
- Incluir capturas y flujos por rol en documentacion.

## Notas operativas

- `npm run db:reset` elimina y recrea `public`.
- `00_init.sql` define el baseline runtime y `backend/db/migrations/` es el camino canonico para cambios incrementales nuevos.
- Los aliases legacy `npm run db:migrate:*` ya fueron retirados del flujo oficial del repo.
- Antes de produccion, definir credenciales de DB y `JWT_SECRET` reales en variables de entorno.
- El repo ya incluye una CI base en `.github/workflows/ci.yml`.
- La CI actual ya corre `backend npm run check:release`, `backend npm run test:ci`, `frontend npm run lint`, `frontend npm run build` y `frontend npm run test:ci`.
- El `.gitignore` excluye dependencias, temporales y datos operativos locales.
- El historial activo de estados usa tablas dedicadas por dominio; las referencias a `estados_documento` quedan solo en SQL legacy conservado como historial tecnico.
