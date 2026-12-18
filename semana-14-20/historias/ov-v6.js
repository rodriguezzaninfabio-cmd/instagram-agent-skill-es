// Capa "llamativa" para la historia de la final: 3 textos con entrada tipo golpe y bloques verdes.
// Uso: node ov-llamativo.js <carpeta_salida> <duración>
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const OUT = process.argv[2], DUR = +process.argv[3], FPS = 30;
const F = '/home/user/sportbar/fuentes/';
const b64 = f => fs.readFileSync(f).toString('base64');
const font = (fam, file, w) => `@font-face{font-family:"${fam}";src:url(data:font/woff2;base64,${b64(F + file)}) format("woff2");font-weight:${w};}`;
const G = '#2bff6a';
const CSS = font('Anton', 'anton-latin-400-normal.woff2', 400) + font('Barlow', 'barlow-latin-400-normal.woff2', 400) + font('Barlow', 'barlow-latin-600-normal.woff2', 600) + `
*{margin:0;padding:0;box-sizing:border-box}
html,body{background:transparent}
body{width:1080px;height:1920px;overflow:hidden;position:relative;color:#fff;-webkit-font-smoothing:antialiased}
.top{position:absolute;inset:0 0 auto 0;height:1060px;background:linear-gradient(180deg,rgba(0,0,0,.88) 0%,rgba(0,0,0,.74) 55%,rgba(0,0,0,0) 100%)}
.bot{position:absolute;inset:auto 0 0 0;height:560px;background:linear-gradient(0deg,rgba(0,0,0,.85) 0%,rgba(0,0,0,.5) 50%,rgba(0,0,0,0) 100%)}
.a{position:absolute;left:76px;right:76px;top:250px;transform-origin:0 0}
.tag{display:inline-block;background:${G};color:#000;font:600 40px/1 Barlow;padding:14px 22px 12px;border-radius:8px;margin-bottom:26px}
h1{font-family:Anton;font-weight:400;font-size:170px;line-height:.96;text-transform:uppercase}
.hl{display:inline-block;background:${G};color:#000;padding:4px 18px 0;margin-top:14px;border-radius:6px}
.lead{font:600 46px/1.25 Barlow;color:#fff;margin-top:26px}
.b{position:absolute;left:76px;right:76px;bottom:330px;font:400 34px/1.35 Barlow;color:#d9dcda}
.b b{font-weight:600;color:#fff}
.fine{font:400 26px/1.3 Barlow;color:#a9adab;margin-top:12px}
`;
const ARW = `<svg width="70" height="56" viewBox="0 0 92 72" style="vertical-align:middle;margin-left:18px"><path d="M4 36h70M50 10l28 26-28 26" fill="none" stroke="#000" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/></svg>`;
const P = [
  { id: 'p1', t0: 0.1, t1: 4.0, h: `<div class="tag">Sábado 19 · 19:30</div><h1>River<br>vs Belgrano</h1><div class="lead">La final del Trofeo de Campeones.</div>` },
  { id: 'p2', t0: 4.0, t1: 6.8, h: `<div class="tag">Respondé con tu resultado</div><h1 style="font-size:140px">Acertá<br>el resultado</h1><h1 style="font-size:96px"><span class="hl">Desayuno gratis</span></h1><div class="lead">El domingo, para el que la pegue.</div>` },
  { id: 'p3', t0: 6.8, t1: 8.8, h: `<div class="tag">Sábado 19:30</div><h1 style="font-size:150px">Te esperamos</h1><h1 style="font-size:104px"><span class="hl">Pantalla gigante</span></h1><div class="lead">Vení a ver la final con café y medialunas.</div>` },
  { id: 'p4', t0: 8.8, t1: 99, h: `<div class="tag">Ganate el desayuno del domingo</div><h1 style="font-size:210px">Participá</h1><h1 style="font-size:70px;white-space:nowrap"><span class="hl" id="arw">En la siguiente historia${ARW}</span></h1>` },
];
const html = `<div class="top"></div><div class="bot"></div>` + P.map(p => `<div class="a" id="${p.id}">${p.h}</div>`).join('') +
  `<div class="b" id="b"><b>SportBar Café</b><br>Almafuerte y 3 de Febrero, Paraná<div class="fine" id="f">Si aciertan varios, sorteamos el desayuno entre todos.</div></div>`;
(async () => {
  fs.rmSync(OUT, { recursive: true, force: true }); fs.mkdirSync(OUT, { recursive: true });
  const br = await chromium.launch(); const p = await br.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.setContent(`<style>${CSS}</style>${html}`); await p.evaluate(() => document.fonts.ready);
  const N = Math.round(DUR * FPS);
  for (let i = 0; i < N; i++) {
    const t = i / FPS;
    await p.evaluate(([t, P]) => {
      const cl = x => Math.min(Math.max(x, 0), 1);
      const back = x => { x = cl(x); const c = 1.7; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); }; // golpe con rebote
      P.forEach(q => {
        const el = document.getElementById(q.id);
        const k = cl((t - q.t0) / .38), out = cl((t - (q.t1 - .22)) / .22);
        const on = t >= q.t0 && t < q.t1;
        const s = 1.18 - .18 * back(k);
        el.style.opacity = on ? Math.min(1, k * 2.2) * (1 - out) : 0;
        el.style.transform = `scale(${on ? s * (1 - out * .06) : 1})`;
      });
      const g = cl(t / .3); document.querySelector('.top').style.opacity = g; document.querySelector('.bot').style.opacity = g;
      const ib = cl((t - .6) / .4); document.getElementById('b').style.opacity = ib;
      const a = document.querySelector('#arw svg'); a.style.transform = `translateX(${Math.max(0, Math.sin((t - 9.2) * 7)) * 16}px)`;
      const f = document.getElementById('f'); f.style.opacity = (t >= 4.0 && t < 6.8) ? cl((t - 4.1) / .3) * (1 - cl((t - 6.6) / .2)) : 0;
    }, [t, P]);
    await p.screenshot({ path: path.join(OUT, String(i).padStart(4, '0') + '.png'), omitBackground: true });
  }
  await br.close(); console.log('frames', N);
})();
