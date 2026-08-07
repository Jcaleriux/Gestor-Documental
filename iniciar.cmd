@echo off
cd /d "%~dp0"
title SendaDocs - Desarrollo

where node >nul 2>nul
if errorlevel 1 (
  echo No se encontro Node.js. Instala Node.js 20 o superior.
  pause
  exit /b 1
)

node scripts\start-dev.js
if errorlevel 1 (
  echo.
  echo SendaDocs no pudo iniciar correctamente.
  echo Si faltan dependencias, ejecuta: corepack pnpm install
  pause
)
