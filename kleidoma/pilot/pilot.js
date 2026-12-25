// ΚΛΕΙΔΩΜΑ, πιλοτικός έλεγχος. Διαβάζει μόνο το δημόσιο site, δεν αλλάζει τίποτα.
// Χρήση: node pilot.js <chromium|webkit> <φάκελος αποτελεσμάτων>
const pw = require('playwright'), fs = require('fs');
const [engine = 'chromium', out = 'out'] = process.argv.slice(2);
const SITE = 'https://www.studiobiograph.com/';
const sleep = ms => new Promise(r => setTimeout(r, ms));
const MOB = { viewport: { width: 390, height: 664 }, deviceScaleFactor: 1, isMobile: true, hasTouch: true, userAgent: pw.devices['iPhone 13'].userAgent };
const N = ':not(#z1)'.repeat(12);
const BREAK = {
  menu: `html body${N} .header-menu{height:48px!important;bottom:auto!important}`,
  visuals: `html body${N} .frame{height:300px!important}`,
  scope: `html body${N} .hb .colo .val{max-width:none!important;width:350px!important}`,
};
const LOCK = '@media all{}@layer lock{.header--menu-open .header-menu{height:100dvh!important}' +
  '@media (max-width:767px){.bgp-nk .frame{height:39.71svh!important}.bgp-nk .hb .colo .val{width:auto!important;max-width:293.175px!important}}}';

async function open(ctx, path, css) {
  const p = await ctx.newPage();
  if (css !== undefined) await p.route(/custom-css\/.*custom\.css/, async r => {
    if (css === null) return r.fulfill({ status: 200, contentType: 'text/css', body: '' });
    const live = await r.fetch(); return r.fulfill({ response: live, body: (await live.text()) + css });
  });
  for (let i = 0; i < 6; i++) {
    const r = await p.goto(SITE + path, { waitUntil: 'domcontentloaded', timeout: 60000 });
    if (r.status() === 200) break;
    console.log('  ', path || 'home', r.status(), 'αναμονή'); await sleep(8000 * (i + 1));
  }
  await p.evaluate(() => document.documentElement.classList.remove('wf-loading'));
  await sleep(3500);
  return p;
}
async function measure(p) {
  const m = await p.evaluate(() => {
    const A = s => [...document.querySelectorAll(s)], R = e => e.getBoundingClientRect(), vis = e => R(e).width > 0;
    const logo = A('#header a img, #header a svg, #header .header-title-text a, #header a').filter(e => vis(e) && R(e).x >= 0 && R(e).x < 200)[0];
    const bur = A('#header .header-burger-btn').filter(vis)[0], c = e => R(e).y + R(e).height / 2;
    const ctaEl = A('.hb a').filter(vis)[0], cta = ctaEl && R(ctaEl).right;
    const val = A('.hb .colo .val').map(e => R(e).right);
    return { bg: getComputedStyle(document.documentElement).backgroundColor,
      align: logo && bur ? Math.abs(c(logo) - c(bur)) : null,
      overflow: document.documentElement.scrollWidth - innerWidth,
      scopeOver: cta ? Math.max(...val) - cta : null,
      frames: A('.bgp-nk .frame').filter(vis).map(e => [Math.round(R(e).width), Math.round(R(e).height)].join('x')),
      sticky: A('.content-wrapper').filter(e => getComputedStyle(e).position === 'sticky').length };
  });
  const b = p.locator('#header .header-burger-btn:visible').first();
  if (await b.count()) { await b.evaluate(e => e.click()); await sleep(1200);
    m.menu = await p.evaluate(() => { const r = document.querySelector('.header-menu').getBoundingClientRect(); return [r.top, r.bottom, innerHeight].map(Math.round); }); }
  return m;
}
const verdict = (m, path) => {
  const home = path === '';
  const t = { 'Χρώμα φόντου': m.bg === (home ? 'rgb(255, 255, 255)' : 'rgb(11, 11, 11)') };
  if (m.align !== null) t['Burger στην ευθεία του logo'] = m.align <= 1;
  t['Μενού σε όλη την οθόνη'] = !!m.menu && m.menu[0] <= 0 && m.menu[1] >= m.menu[2];
  t['Καμία οριζόντια κύλιση'] = m.overflow <= 0;
  if (m.scopeOver !== null) t['Scope μέχρι το CTA'] = m.scopeOver <= 0.5;
  if (m.frames.length) t['Web visuals 469x264'] = m.frames.every(f => { const [w, h] = f.split('x'); return Math.abs(w - 469) <= 1 && Math.abs(h - 264) <= 1; });
  t['Κανένα sticky content-wrapper'] = m.sticky === 0;
  return t;
};
(async () => {
  fs.mkdirSync(out, { recursive: true });
  const b = await pw[engine].launch(), res = { engine, version: b.version(), runs: [] };
  const plan = [
    ['live', 'nikol-pilates'], ['live', 'coffee-science'], ['live', ''],
    ['σπασμένο μενού', 'nikol-pilates', BREAK.menu], ['σπασμένο μενού + κλείδωμα', 'nikol-pilates', BREAK.menu + LOCK],
    ['σπασμένα visuals', 'nikol-pilates', BREAK.visuals], ['σπασμένα visuals + κλείδωμα', 'nikol-pilates', BREAK.visuals + LOCK],
    ['σπασμένο Scope', 'nikol-pilates', BREAK.scope], ['σπασμένο Scope + κλείδωμα', 'nikol-pilates', BREAK.scope + LOCK],
    ['χαμένο CSS', 'nikol-pilates', null]];
  for (const [name, path, css] of plan) {
    const ctx = await b.newContext(MOB);
    try { const p = await open(ctx, path, css), m = await measure(p), v = verdict(m, path), bad = Object.keys(v).filter(k => !v[k]);
      res.runs.push({ name, path: path || 'home', m, bad });
      console.log(name, '|', path || 'home', '|', Object.keys(v).length - bad.length + '/' + Object.keys(v).length, bad.join(', '), JSON.stringify(m));
    } catch (e) { res.runs.push({ name, path, error: e.message.slice(0, 200) }); console.log(name, 'ΣΦΑΛΜΑ', e.message.slice(0, 200)); }
    await ctx.close(); await sleep(1500);
  }
  fs.writeFileSync(`${out}/${engine}.json`, JSON.stringify(res, null, 1)); await b.close();
})();
