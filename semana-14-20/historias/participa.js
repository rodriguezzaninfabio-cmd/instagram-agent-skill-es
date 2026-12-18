// Historia "Participá": cómo entrar al concurso del desayuno. 1080x1920 JPEG.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const F = '/home/user/sportbar/fuentes/', IM = '/home/user/sportbar/carrusel-carta-v2/img/';
const b64 = f => fs.readFileSync(f).toString('base64');
const font = (fam, file, w) => `@font-face{font-family:"${fam}";src:url(data:font/woff2;base64,${b64(F + file)}) format("woff2");font-weight:${w};}`;
const G = '#2bff6a';
const CSS = font('Anton', 'anton-latin-400-normal.woff2', 400) + font('Barlow', 'barlow-latin-400-normal.woff2', 400) + font('Barlow', 'barlow-latin-600-normal.woff2', 600) + `
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;overflow:hidden;position:relative;background:#000;color:#fff;-webkit-font-smoothing:antialiased}
.ph{position:absolute;inset:0;background:url(data:image/jpeg;base64,${b64(IM + 'mesa.jpg')}) 50% 60%/cover;filter:contrast(1.06) saturate(.95) brightness(.9)}
.sh{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.9) 0%,rgba(0,0,0,.8) 38%,rgba(0,0,0,.35) 58%,rgba(0,0,0,.55) 78%,rgba(0,0,0,.92) 100%)}
.top{position:absolute;left:76px;right:76px;top:250px}
.tag{display:inline-block;background:${G};color:#000;font:600 42px/1 Barlow;padding:15px 24px 13px;border-radius:8px}
h1{font-family:Anton;font-weight:400;font-size:230px;line-height:.92;text-transform:uppercase;margin-top:26px}
.lead{font:600 50px/1.25 Barlow;margin-top:26px}
.score{position:absolute;left:76px;right:76px;top:1080px;display:flex;align-items:center;justify-content:space-between;background:rgba(0,0,0,.72);border:3px solid ${G};border-radius:22px;padding:34px 40px}
.team{font-family:Anton;font-size:78px;text-transform:uppercase;line-height:1}
.box{width:118px;height:132px;border:4px solid #fff;border-radius:14px;display:flex;align-items:center;justify-content:center;font-family:Anton;font-size:92px;color:${G}}
.dash{font-family:Anton;font-size:70px;margin:0 14px}
.mid{display:flex;align-items:center}
.how{position:absolute;left:76px;right:76px;top:1310px;font:400 40px/1.35 Barlow;color:#e9ebea}
.how b{font-weight:600;color:#fff}
.fine{position:absolute;left:76px;right:76px;bottom:330px;font:400 28px/1.35 Barlow;color:#aeb2b0}
`;
const html = `<div class="ph"></div><div class="sh"></div>
<div class="top"><div class="tag">Final River vs Belgrano · Sábado 19:30</div><h1>Participá</h1>
<div class="lead">Acertá el resultado y ganate<br>un desayuno el domingo.</div></div>
<div class="score"><div class="team">River</div><div class="mid"><div class="box">?</div><div class="dash">-</div><div class="box">?</div></div><div class="team">Belgrano</div></div>
<div class="how"><b>¿Cómo?</b> Respondé esta historia con tu resultado.<br>Por ejemplo: <b>River 2 - 1 Belgrano</b>.</div>
<div class="fine">Vale el resultado final, con alargue y penales incluidos. Si aciertan varios, sorteamos el desayuno entre todos. SportBar Café, Almafuerte y 3 de Febrero, Paraná.</div>`;
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.setContent(`<style>${CSS}</style>${html}`); await p.evaluate(() => document.fonts.ready);
  await p.screenshot({ path: path.join(__dirname, 'historia-participa.jpg'), type: 'jpeg', quality: 92 });
  await b.close(); console.log('ok');
})();
