// Capabilities v10 = v9 + ΕΞΟΔΟΣ ΧΩΡΙΣ ΣΚΑΛΩΜΑ. patch(html, chunk, css): chunk = cap-{en,el}.txt, css = exit.css
function patch(h, chunk, css) {
  const once = (s, k) => { if (s.split(k).length !== 2) throw Error('anchor ' + k.slice(0, 40)); return s.indexOf(k) };
  const [mob, desk] = css.split('/*@@DESKTOP@@*/');
  const how = once(h, '<div id="how" class="gzw">');
  const a = h.lastIndexOf('<style', how), end = '</section></div>', b = h.indexOf(end, how) + end.length;
  if (a < 0 || !h.slice(a, how).includes('ΤΟ ΒΛΕΜΜΑ')) throw Error('chunk');
  h = h.slice(0, a) + chunk.trim() + h.slice(b);
  const O = 'animation-range:entry 82% exit 18%,entry 82% exit 18%}';
  const i = once(h, O), n = 'animation-range:contain -8svh contain 286svh,contain -8svh contain 78svh}';
  const j = h.indexOf('</style>', i);
  return h.slice(0, i) + n + mob + h.slice(i + O.length, j) + desk + h.slice(j);
}
if (typeof module !== 'undefined') module.exports = patch;
