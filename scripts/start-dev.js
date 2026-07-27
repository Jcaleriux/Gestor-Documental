const { spawn } = require('node:child_process');
const path = require('node:path');

const repoRoot = path.resolve(__dirname, '..');

const services = [
  {
    name: 'backend',
    cwd: path.join(repoRoot, 'backend'),
    entry: path.join(repoRoot, 'backend', 'server.js'),
  },
  {
    name: 'frontend',
    cwd: path.join(repoRoot, 'frontend'),
    entry: path.join(repoRoot, 'frontend', 'node_modules', 'vite', 'bin', 'vite.js'),
  },
];

const children = new Set();
let stopping = false;

function stopAll(exitCode = 0) {
  if (stopping) return;
  stopping = true;

  for (const child of children) {
    if (!child.killed) child.kill();
  }

  setTimeout(() => process.exit(exitCode), 250);
}

console.log('Iniciando SendaDocs...');
console.log('Frontend: http://localhost:5173');
console.log('Presiona Ctrl+C para detener frontend y backend.\n');

for (const service of services) {
  const child = spawn(process.execPath, [service.entry], {
    cwd: service.cwd,
    env: process.env,
    stdio: 'inherit',
  });

  children.add(child);

  child.on('error', (error) => {
    console.error(`No se pudo iniciar ${service.name}: ${error.message}`);
    stopAll(1);
  });

  child.on('exit', (code, signal) => {
    children.delete(child);
    if (stopping) return;

    const reason = signal ? `señal ${signal}` : `código ${code ?? 0}`;
    console.error(`${service.name} se detuvo (${reason}). Cerrando el otro servicio...`);
    stopAll(code ?? 1);
  });
}

process.on('SIGINT', () => stopAll(0));
process.on('SIGTERM', () => stopAll(0));
