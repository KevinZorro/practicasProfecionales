// Capturas de pantalla por rol para los manuales de usuario.
// Uso: node capturas.js <carpeta-salida> [solo-prefijo]
const { chromium } = require('playwright');
const path = require('path');

const BASE = 'http://127.0.0.1:8000';
const OUT = process.argv[2];
const SOLO = process.argv[3] || '';

async function entrar(browser, usuarioId, opciones = {}) {
  const ctx = await browser.newContext({
    viewport: opciones.movil ? { width: 390, height: 844 } : { width: 1440, height: 900 },
    deviceScaleFactor: 1,
    isMobile: !!opciones.movil,
    hasTouch: !!opciones.movil,
    locale: 'es-CO',
    timezoneId: 'America/Bogota',
  });
  const page = await ctx.newPage();
  await page.goto(BASE + '/desarrollo/acceso');
  await page.selectOption('#usuario', String(usuarioId));
  await Promise.all([page.waitForNavigation(), page.locator('form button[type=submit], form button').last().click()]);
  return { ctx, page };
}

async function foto(page, nombre, { completa = true } = {}) {
  if (SOLO && !nombre.startsWith(SOLO)) return;
  await page.waitForLoadState('networkidle');
  await page.waitForTimeout(400);
  const vp = page.viewportSize();
  if (completa) {
    const alto = await page.evaluate(() => Math.max(document.documentElement.scrollHeight, document.body.scrollHeight));
    await page.setViewportSize({ width: vp.width, height: Math.min(Math.max(alto, vp.height), 2600) });
    await page.waitForTimeout(300);
  }
  await page.screenshot({ path: path.join(OUT, nombre + '.png') });
  if (completa) await page.setViewportSize(vp);
  console.log('ok', nombre);
}

async function ir(page, ruta) {
  await page.goto(BASE + ruta);
  await page.waitForLoadState('networkidle');
}

(async () => {
  const browser = await chromium.launch();

  // ---------- DOCENTE (Luis Fernando Guzmán, 5) ----------
  {
    const { ctx, page } = await entrar(browser, 5);
    await ir(page, '/panel'); await foto(page, 'docente-01-hoy');
    await ir(page, '/panel/mis-solicitudes'); await foto(page, 'docente-02-mis-solicitudes');
    await ir(page, '/panel/solicitudes/nueva');
    await page.selectOption('#materiaId', { index: 1 });
    await page.waitForTimeout(600);
    await page.selectOption('#casoClinicoId', { index: 1 });
    await page.waitForTimeout(800);
    await page.fill('#grupo', 'B');
    await page.fill('#busquedaEstudiante', 'a');
    await page.waitForTimeout(900);
    await foto(page, 'docente-03-nueva-solicitud');
    await ir(page, '/panel/solicitudes/1'); await foto(page, 'docente-04-expediente');
    await ir(page, '/panel/mi-formato'); await foto(page, 'docente-08-mi-formato');
    await ir(page, '/panel/calendario'); await page.waitForTimeout(800); await foto(page, 'docente-09-calendario', { completa: false });
    await ctx.close();
  }
  // Docente con sesión de evaluación (Óscar Iván Tovar, 7)
  {
    const { ctx, page } = await entrar(browser, 7);
    await ir(page, '/panel/solicitudes/3/participantes'); await foto(page, 'docente-05-participantes');
    await ir(page, '/panel/evaluaciones'); await foto(page, 'docente-06-evaluaciones');
    // Registrar la evaluación y llenar una parte para la captura.
    if (!SOLO || 'docente-07'.startsWith(SOLO) || SOLO === 'docente') {
      const sel = page.locator('select[id^=tipo-]').first();
      if (await sel.count()) {
        await sel.selectOption({ index: 1 });
        await Promise.all([page.waitForURL(/evaluaciones\/\d+/), page.getByRole('button', { name: 'Registrar evaluación' }).first().click()]);
        await page.waitForLoadState('networkidle');
        const agregarTodos = page.getByRole('button', { name: 'Agregar a todos los que pueden ingresar' });
        if (await agregarTodos.count()) { await agregarTodos.click(); await page.waitForTimeout(1200); }
        const casillas = page.locator('input.casilla[type=checkbox]');
        const n = await casillas.count();
        for (let i = 0; i < Math.min(n, 3); i++) { await casillas.nth(i).click(); await page.waitForTimeout(400); }
        const aprobado = page.getByRole('button', { name: 'Aprobado', exact: true }).first();
        if (await aprobado.count()) { await aprobado.click(); await page.waitForTimeout(700); }
      }
    }
    await foto(page, 'docente-07-registro-evaluacion');
    await ctx.close();
  }

  // ---------- ESTUDIANTE ----------
  {
    const { ctx, page } = await entrar(browser, 11); // María Casanova: formato verificado, con resultados
    await ir(page, '/panel'); await foto(page, 'estudiante-01-hoy');
    await ir(page, '/panel/mis-resultados'); await foto(page, 'estudiante-02-mis-resultados');
    await ir(page, '/panel/calendario'); await page.waitForTimeout(800); await foto(page, 'estudiante-04-calendario', { completa: false });
    await ctx.close();
  }
  {
    const { ctx, page } = await entrar(browser, 10); // Alexia Fajardo: formato pendiente
    await ir(page, '/panel/mi-formato'); await foto(page, 'estudiante-03-mi-formato');
    await ctx.close();
  }
  {
    const { ctx, page } = await entrar(browser, 10, { movil: true });
    await ir(page, '/panel/mi-formato'); await foto(page, 'estudiante-05-celular-mi-formato');
    await ctx.close();
  }

  // ---------- SUPERVISOR (Patricia Elena Ruiz, 9) ----------
  {
    const { ctx, page } = await entrar(browser, 9);
    await ir(page, '/panel'); await foto(page, 'supervisor-01-hoy');
    await ir(page, '/panel/supervision'); { const ops = await page.locator('#periodo option').count(); await page.selectOption('#periodo', { index: ops - 1 }); await page.waitForTimeout(1200); }
    await foto(page, 'supervisor-02-evaluaciones-de-mis-docentes');
    await ctx.close();
  }

  // ---------- ADMINISTRATIVO (Jorge Andrés Peña, 3) ----------
  {
    const { ctx, page } = await entrar(browser, 3);
    await ir(page, '/panel'); await foto(page, 'administrativo-01-hoy');
    await ir(page, '/panel/solicitudes'); await foto(page, 'administrativo-02-bandeja');
    await ir(page, '/panel/solicitudes/1'); await foto(page, 'administrativo-03-revisar');
    await ir(page, '/panel/preparaciones?fecha=2026-12-02');
    const preparar = page.getByRole('button', { name: 'Preparar escenario' }).first();
    if (await preparar.count()) { await preparar.click(); await page.waitForTimeout(1200); }
    await foto(page, 'administrativo-04-preparacion');
    await ir(page, '/panel/sesiones-apartadas'); await foto(page, 'administrativo-05-sesiones-apartadas');
    await ir(page, '/panel/solicitudes/4/formato-intramural'); await foto(page, 'administrativo-06-formato-intramural');
    await ir(page, '/panel/solicitudes/4/novedades'); await foto(page, 'administrativo-07-novedades');
    await ir(page, '/panel/inventario'); await foto(page, 'administrativo-08-inventario', { completa: false });
    const mover = page.locator('table button', { hasText: '→' }).first();
    if (await mover.count()) { await mover.click(); await page.waitForTimeout(900); await mover.scrollIntoViewIfNeeded().catch(() => {}); }
    await foto(page, 'administrativo-09-mover-unidades', { completa: false });
    await ir(page, '/panel/inventario/disponibilidad');
    await page.selectOption('#itemId', { index: 1 });
    await page.fill('#fecha', '2026-12-02');
    await page.fill('#horaInicio', '08:00'); await page.fill('#horaFin', '10:00');
    await page.getByRole('button', { name: 'Consultar' }).click(); await page.waitForTimeout(900);
    await foto(page, 'administrativo-10-disponibilidad');
    await ir(page, '/panel/reposicion'); await foto(page, 'administrativo-11-reposicion');
    await ir(page, '/panel/formatos-confidencialidad'); await foto(page, 'administrativo-12-formatos', { completa: false });
    await ir(page, '/panel/formatos-confidencialidad/estado'); await foto(page, 'administrativo-13-quien-lo-tiene-al-dia', { completa: false });
    await ir(page, '/panel/periodo-academico'); await foto(page, 'administrativo-14-periodo-academico');
    await ctx.close();
  }

  // ---------- COORDINACIÓN (Claudia Patricia Ríos, 2) ----------
  {
    const { ctx, page } = await entrar(browser, 2);
    await ir(page, '/panel/bloqueos'); await foto(page, 'coordinador-03-bloqueos');
    await ir(page, '/panel/bitacora'); await foto(page, 'coordinador-04-bitacora', { completa: false });
    await ir(page, '/panel/reportes'); await foto(page, 'coordinador-05-reportes', { completa: false });
    await ir(page, '/panel/evaluaciones'); await foto(page, 'coordinador-06-evaluaciones');
    await ir(page, '/panel/inventario'); await foto(page, 'coordinador-07-inventario-baja', { completa: false });
    await ctx.close();
  }

  await browser.close();
})();
