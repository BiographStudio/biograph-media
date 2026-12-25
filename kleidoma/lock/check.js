// ΚΛΕΙΔΩΜΑ: έλεγχος συμβολαίων. Διαβάζει μόνο, δεν γράφει ποτέ στο Squarespace.
// node check.js golden <css|live> <golden.json>   γράφει τις εγκεκριμένες τιμές
// node check.js check  <css|live> <golden.json>   συγκρίνει, exit 1 αν κάτι άλλαξε
// Επιλογές: --html=<φάκελος με σελίδες> (αλλιώς live, αργά)  --w=390,820,1536  --pages=a,b  --engine=webkit  --dir=<φάκελος cache>
const pw = require('playwright'), fs = require('fs');
const [mode, cssArg, goldFile] = process.argv.slice(2);
const opt = Object.fromEntries(process.argv.slice(5).map(a => a.replace(/^--/, '').split('=')));
const NAMES = ['home', 'work', 'about', 'capabilities', 'contact', 'ai-productions', 'zahara', 'the-crete-collection', 'coffee-science', 'nikol-pilates', 'food-style', 'titan-office', 'aether-development'];
const PAGES = opt.pages ? opt.pages.split(',') : NAMES.flatMap(p => [p, 'el-' + p]);
const HEIGHT = { 390: 664, 820: 1180, 1536: 730 }, WIDTHS = (opt.w || '390,820,1536').split(',').map(Number);
const css = cssArg === 'live' ? null : fs.readFileSync(cssArg);
const sleep = ms => new Promise(r => setTimeout(r, ms));
// Ό,τι εδώ είναι κανόνας του Πέτρου, όχι απλή μέτρηση: δεν περνάει ούτε με νέο golden.
const RULES = m => {
  const bad = [];
  if (m.overflow > 0) bad.push('οριζόντια κύλιση ' + m.overflow + 'px');
  if (m.logo && m.burger && Math.abs(m.logo[1] + m.logo[3] / 2 - m.burger[1] - m.burger[3] / 2) > 1) bad.push('burger εκτός ευθείας logo');
  if (!m.menu || m.menu.box[1] > 0 || m.menu.box[3] < m.menu.vh - 1) bad.push('μενού όχι σε όλη την οθόνη');
  if (m.menu && m.menu.items.length < 5) bad.push('λείπουν επιλογές μενού');
  if (m.w < 768 && m.cta[0] && m.vals.some(v => v[2] + v[4] > m.cta[0][2] + m.cta[0][4] + 1)) bad.push('Scope πιο έξω από το CTA');
  return bad;
};
const measure = w => {
  const A = s => [...document.querySelectorAll(s)], n = v => +v.toFixed(1), cs = getComputedStyle;
  const R = e => { const r = e.getBoundingClientRect(); return [n(r.x), n(r.y + scrollY), n(r.width), n(r.height)]; };
  const V = e => e.getBoundingClientRect().width > 0, px = v => { const f = parseFloat(v); return isNaN(f) ? v : n(f); };
  const m = { w, bg: cs(document.documentElement).backgroundColor, overflow: Math.max(0, document.documentElement.scrollWidth - innerWidth) };
  const b = A('#header .header-burger-btn').filter(V)[0], l = A('#header a').filter(e => { const r = e.getBoundingClientRect(); return r.width > 0 && r.x >= 0 && r.y < 100; })[0];
  m.burger = b && R(b); m.logo = l && R(l);
  m.h1 = A('.bgp .ko h1,h1.bio-kh').filter(V).map(e => [px(cs(e).fontSize), px(cs(e).lineHeight), px(cs(e).marginLeft), ...R(e).slice(0, 2)]);
  m.vals = A('.hb .colo .val,.bio-hb .v').filter(V).map(e => [px(cs(e).fontSize), cs(e).maxWidth, ...R(e)]);
  m.cta = A('.hb a,.bio-hb a').filter(V).slice(0, 1).map(e => [px(cs(e).fontSize), px(cs(e).borderTopLeftRadius), ...R(e)]);
  m.visuals = A('.frame i,.sqs-block,.fe-block').filter(e => { const r = e.getBoundingClientRect(); return r.height > 200 && Math.abs(r.width / r.height - 16 / 9) < .03; })
    .map(e => R(e).slice(2).map(Math.round).join('x')).reduce((o, k) => (o[k] = (o[k] || 0) + 1, o), {});
  m.lead = A('.bgp #brief .lead,.bgp .bz .lead').filter(V).map(e => [px(cs(e).fontSize), px(cs(e).lineHeight)]);
  m.next = A('#next h2,#next a').filter(V).slice(0, 3).map(e => [px(cs(e).fontSize), R(e)[0]]);
  m.stickyWrappers = A('.content-wrapper').filter(e => cs(e).position === 'sticky').length;
  return m;
};
async function one(b, page, w) {
  const c = await b.newContext({ viewport: { width: w, height: HEIGHT[w] || 800 }, isMobile: w < 1000, hasTouch: w < 1000 }), p = await c.newPage();
  await p.route('**/*', r => {
    const q = r.request(), u = q.url();
    if (opt.html && q.isNavigationRequest() && /^https:\/\/www\.studiobiograph\.com/.test(u)) return r.fulfill({ contentType: 'text/html', path: `${opt.html}/${page}.html` });
    if (css && /custom-css\/.*custom\.css/.test(u)) return r.fulfill({ contentType: 'text/css', body: css });
    if (/\.(mp4|mov|webm|m3u8)(\?|$)|typekit|google/.test(u)) return r.abort();
    return r.continue();
  });
  try {
    for (let i = 1; i < 7; i++) { const r = await p.goto('https://www.studiobiograph.com/' + (page === 'home' ? '' : page), { waitUntil: 'domcontentloaded', timeout: 45000 }); if (r.status() === 200) break; await sleep(6000 * i); }
    await p.evaluate(() => document.documentElement.classList.remove('wf-loading')); await p.waitForTimeout(2500);
    const m = await p.evaluate(measure, w);
    await p.evaluate(() => { const x = [...document.querySelectorAll('#header .header-burger-btn')].find(e => e.getBoundingClientRect().width); x && x.click(); });
    await p.waitForTimeout(900);
    // Ολοκληρώνει τις μεταβάσεις του μενού, ώστε η μέτρηση να μην εξαρτάται από την ταχύτητα του υπολογιστή
    await p.evaluate(() => document.querySelector('.header').getAnimations({ subtree: true }).forEach(a => { try { a.finish(); } catch (e) {} }));
    await p.waitForTimeout(150);
    m.menu = await p.evaluate(() => { const q = e => { const r = e.getBoundingClientRect(); return [r.x, r.y, r.width, r.height].map(v => +v.toFixed(1)); }, e = document.querySelector('.header-menu');
      return e && { vh: innerHeight, box: q(e), items: [...e.querySelectorAll('.header-menu-nav-item a')].filter(a => a.getBoundingClientRect().height > 0 && getComputedStyle(a).visibility === 'visible').map(q) }; });
    return m;
  } finally { await c.close(); }
}
const near = (a, b, path, d) => {
  if (typeof a === 'number' && typeof b === 'number') { if (Math.abs(a - b) > 1) d.push(`${path}: ${a} → ${b}`); }
  else if (a && b && typeof a === 'object' && typeof b === 'object') { for (const k of new Set([...Object.keys(a), ...Object.keys(b)])) near(a[k], b[k], path + '.' + k, d); }
  else if (a !== b) d.push(`${path}: ${a} → ${b}`);
};
(async () => {
  const b = await pw[opt.engine || 'chromium'].launch(), jobs = WIDTHS.flatMap(w => PAGES.map(p => [p, w])), out = {};
  await Promise.all(Array.from({ length: opt.html ? 5 : 1 }, async () => { for (let j; (j = jobs.shift());) { const [p, w] = j, k = p + '@' + w; for (let t = 0; t < 2; t++) try { out[k] = await one(b, p, w); break; } catch (e) { out[k] = { error: e.message.slice(0, 160) }; } if (!opt.html) await sleep(1500); } }));
  await b.close(); let fail = 0;
  const gold = mode === 'check' ? JSON.parse(fs.readFileSync(goldFile)) : null;
  for (const k of Object.keys(out).sort()) { const d = out[k].error ? ['ΣΦΑΛΜΑ ' + out[k].error] : RULES(out[k]); if (gold && !out[k].error) near(gold[k], out[k], '', d); if (d.length) { fail++; console.log(k + ' | ' + d.slice(0, 6).join(' | ') + (d.length > 6 ? ` | +${d.length - 6}` : '')); } }
  if (mode === 'golden') fs.writeFileSync(goldFile, JSON.stringify(out));
  console.log(`${Object.keys(out).length - fail}/${Object.keys(out).length} πέρασαν`); process.exit(fail ? 1 : 0);
})();
