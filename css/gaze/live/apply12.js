// Capabilities v12 πάνω στο live v11. patch12(html, chunk): chunk = v12-cap-{en,el}.txt
function patch12(h, chunk) {
  const count = (s, k) => s.split(k).length - 1;
  const rep = (a, b) => { if (count(h, a) !== 1) throw Error(count(h, a) + ' ' + a.slice(0, 60)); h = h.replace(a, () => b) };
  // κινητό: οι στάσεις απέχουν όσο ένα σύρσιμο του δάχτυλου, ώστε καμία να μη χάνεται
  rep('.anA{height:calc(100svh + 288svh)}', '.anA{height:calc(100svh + 576svh)}');
  rep('animation-timeline:--an;animation-range:contain 0px contain 288svh}', 'animation-timeline:--an;animation-range:contain 0px contain 576svh}');
  for (let n = 9; n > 1; n--) rep(`.anA>.snp:nth-of-type(${n}){display:block!important;top:${36 * (n - 1)}svh!important`, `.anA>.snp:nth-of-type(${n}){display:block!important;top:${72 * (n - 1)}svh!important`);
  rep('animation-range:contain -8svh contain 286svh,contain -8svh contain 78svh}', 'animation-range:contain -8svh contain 581svh,contain -8svh contain 165svh}');
  rep('.anA:after{top:388svh}', '.anA:after{top:676svh}');
  rep('.gzo:after{top:180svh}', '.gzo:after{top:260svh}');
  const end = '</section></div>', how = h.indexOf('<div id="how" class="gzw">');
  if (count(h, '<div id="how" class="gzw">') !== 1) throw Error('how');
  const a = h.lastIndexOf('<style', how), b = h.indexOf(end, how) + end.length;
  if (!h.slice(a, how).includes('ΤΟ ΒΛΕΜΜΑ')) throw Error('chunk');
  return h.slice(0, a) + chunk.trim() + h.slice(b);
}
if (typeof module !== 'undefined') module.exports = patch12;
