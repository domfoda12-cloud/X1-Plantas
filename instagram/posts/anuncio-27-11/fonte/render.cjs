// Gera as peças do anúncio de 27/11/2026: o carrossel (6 PNG 1080 x 1350) e o reel (MP4 1080 x 1920, 15 s, 30 fps, sem áudio).
// Uso (nesta pasta): node render.cjs [carrossel|reel]   (sem argumento: os dois)
// Precisa do playwright (global: NODE_PATH=%APPDATA%\npm\node_modules), do Chromium (PLAYWRIGHT_BROWSERS_PATH) e do ffmpeg
// (no PATH ou na variável FFMPEG). Os quadros do reel ficam numa pasta temporária, apagada no fim.
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const fs = require('fs');
const os = require('os');
const path = require('path');
const { pathToFileURL } = require('url');

const AQUI = __dirname;
const SAIDA = path.resolve(AQUI, '..');
const FPS = 30, DURACAO = 15;
const FONTES = ['900 40px "Londrina Solid"', '500 40px Inter', '600 40px Inter', '700 40px Inter', '800 40px Inter', '700 40px "JetBrains Mono"'];

async function abrir(b, arquivo, w, h) {
  const pg = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 1 });
  await pg.goto(pathToFileURL(path.join(AQUI, arquivo)).href, { waitUntil: 'networkidle' });
  await pg.evaluate(() => document.fonts.ready);
  // carrega cada peso usado antes de conferir (a fonte só baixa quando algum texto visível pede)
  const falta = await pg.evaluate(async (fs) => { await Promise.all(fs.map(f => document.fonts.load(f, 'Aãç²'))); return fs.filter(f => !document.fonts.check(f, 'Aãç²')); }, FONTES);
  if (falta.length) throw new Error('fonte não carregou: ' + falta.join(', '));
  await pg.evaluate(() => Promise.all([...document.images].map(i => i.complete ? 0 : new Promise(r => { i.onload = i.onerror = r; }))));
  const quebrada = await pg.evaluate(() => [...document.images].filter(i => !i.naturalWidth).map(i => i.getAttribute('src')));
  if (quebrada.length) throw new Error('imagem não abriu: ' + quebrada.join(', '));
  return pg;
}

// Confere cada tela: nada fora da tela nem a menos de 40 px da borda, e nenhum texto encostando em outro (a menos de 12 px).
async function conferir(pg, seletor) {
  return pg.evaluate((sel) => {
    const out = [];
    for (const t of document.querySelectorAll(sel)) {
      const q = t.getBoundingClientRect();
      const blocos = [...t.querySelectorAll('h1,p:not(.topo p),.faixa,.placa,.card,.cel,.pdfs,.grande,.selo,.topo,.ficha,.dig,.cta')]
        .filter(e => getComputedStyle(e).display !== 'none' && getComputedStyle(e).opacity !== '0' && e.getBoundingClientRect().width);
      for (const e of blocos) {
        const r = e.getBoundingClientRect();
        if (r.left < q.left + 40 || r.right > q.right - 40 || r.top < q.top + 40 || r.bottom > q.bottom - 40)
          out.push(`${t.id}: ${e.className || e.tagName} perto da borda (${Math.round(r.left - q.left)}, ${Math.round(r.top - q.top)}, ${Math.round(q.right - r.right)}, ${Math.round(q.bottom - r.bottom)})`);
      }
      const textos = blocos.filter(e => !e.closest('.placa') || e.classList.contains('placa'));
      for (let i = 0; i < textos.length; i++) for (let j = i + 1; j < textos.length; j++) {
        const a = textos[i], b = textos[j];
        if (a.contains(b) || b.contains(a)) continue;
        const r = a.getBoundingClientRect(), s = b.getBoundingClientRect(), m = 12;
        if (r.left < s.right + m && s.left < r.right + m && r.top < s.bottom + m && s.top < r.bottom + m)
          out.push(`${t.id}: ${a.className || a.tagName} encosta em ${b.className || b.tagName}`);
      }
    }
    return out;
  }, seletor);
}

async function carrossel(b) {
  const pg = await abrir(b, 'carrossel.html', 1080, 1350);
  const avisos = await conferir(pg, '.tela');
  const telas = await pg.$$('.tela');
  for (let i = 0; i < telas.length; i++) await telas[i].screenshot({ path: path.join(SAIDA, `carrossel-0${i + 1}.png`) });
  console.log(`carrossel: ${telas.length} telas`, avisos.length ? '\n  ' + avisos.join('\n  ') : '(nada encostando)');
  await pg.close();
}

function ffmpeg() {
  if (process.env.FFMPEG) return process.env.FFMPEG;
  try { execFileSync('ffmpeg', ['-version'], { stdio: 'ignore' }); return 'ffmpeg'; } catch (e) { /* procura o do winget */ }
  const base = path.join(process.env.LOCALAPPDATA || '', 'Microsoft', 'WinGet', 'Packages');
  for (const d of fs.existsSync(base) ? fs.readdirSync(base) : []) {
    if (!d.startsWith('Gyan.FFmpeg')) continue;
    for (const s of fs.readdirSync(path.join(base, d))) {
      const f = path.join(base, d, s, 'bin', 'ffmpeg.exe');
      if (fs.existsSync(f)) return f;
    }
  }
  throw new Error('ffmpeg não encontrado (ponha no PATH ou na variável FFMPEG)');
}

async function reel(b) {
  const pg = await abrir(b, 'reel.html', 1080, 1920);
  const avisos = [];
  for (const t of [0, 1, 2, 3.5, 5, 6.5, 8, 9.5, 11, 12.5, 13, 14.5]) {  // o 1º quadro de cada cena (com o soco de zoom) e o meio, já assentada
    await pg.evaluate((x) => window.quadro(x), t);
    avisos.push(...(await conferir(pg, '#palco')).map(a => `${t} s · ${a}`));
    // zona livre do reel impulsionado (pesquisas/video.md): entre 269 e 1248 px de altura, 65 px dos lados
    avisos.push(...(await pg.evaluate(() => [...document.querySelectorAll('.topo,.rodape,.ativa .placa,.ativa .card,.ativa .ficha,.ativa .faixa,.ativa .dig,.ativa .dig2,.ativa .cel,.ativa .cta,.ativa .cta2')]
      .map(e => [e.className, e.getBoundingClientRect()])
      .filter(([, r]) => r.bottom > 1248 || r.top < 269 || r.left < 65 || r.right > 1015)
      .map(([c, r]) => `${c} fora da zona livre (direita ${Math.round(r.right)}, baixo ${Math.round(r.bottom)}, topo ${Math.round(r.top)})`)))
      .map(a => `${t} s · ${a}`));
    if (process.env.PREVIA) await pg.screenshot({ path: path.join(process.env.PREVIA, `reel-${t}s.png`) });
  }
  console.log('reel: conferência', avisos.length ? '\n  ' + avisos.join('\n  ') : '(nada encostando, tudo na zona livre)');
  if (process.env.SO_CONFERIR) { await pg.close(); return; }
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'reel-'));
  try {
    const total = FPS * DURACAO;
    for (let i = 0; i < total; i++) {
      await pg.evaluate((x) => window.quadro(x), i / FPS);
      await pg.screenshot({ path: path.join(tmp, `q_${String(i).padStart(4, '0')}.png`) });
      if (i % 90 === 0) console.log(`  quadro ${i}/${total}`);
    }
    execFileSync(ffmpeg(), ['-y', '-loglevel', 'error', '-framerate', String(FPS), '-i', path.join(tmp, 'q_%04d.png'),
      '-c:v', 'libx264', '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-crf', '14', '-preset', 'slow', '-tune', 'stillimage',
      '-r', String(FPS), '-an', '-movflags', '+faststart', path.join(SAIDA, 'reel.mp4')], { stdio: 'inherit' });
    console.log('reel pronto:', path.join(SAIDA, 'reel.mp4'));
  } finally { fs.rmSync(tmp, { recursive: true, force: true }); }
  await pg.close();
}

(async () => {
  const o = process.argv[2];
  const b = await chromium.launch();
  try {
    if (!o || o === 'carrossel') await carrossel(b);
    if (!o || o === 'reel') await reel(b);
  } finally { await b.close(); }
})().catch((e) => { console.error(e.message || e); process.exit(1); });
