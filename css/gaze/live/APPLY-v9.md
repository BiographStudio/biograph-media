# Εκκρεμεί live: v9 (23 Δεκ, αντικαθιστά v8)
Πηγή κειμένων: jsDelivr @78a5fda2c482a48c5b9c12e639f569d51d7632fa css/gaze/live/. sha256:
e4d92c42eb71a462  cap-el.txt
54753d561e385548  cap-en.txt
0ea19455c0793e46  menu.txt
cf292d466022489a  page-el.txt
a625a6719250a69d  page-en.txt
Από tab /config/pages: φρέσκο GET /api/pages/by-collection-id/<id>, backup IndexedDB ccfiles/f (pg_backup_23dec_gaze9_<cid>), PUT (X-CSRF-Token = crumb), νέο GET για έλεγχο.
1. Capabilities (EN 6af30969bf602e6c7fe88f35, ΕΛ 6b113e0940807b6e701ed915): από το τελευταίο `<style>` πριν το `<div id="how" class="gzw">` (περιέχει ΤΟ ΒΛΕΜΜΑ) ως το `</section></div>` με cap-{en,el}.txt. ΖΗΤΗΘΗΚΕ ρητά, μπαίνει μόλις ανοίξει ο Chrome.
2. AI Productions (EN 6b2a7bcf760b4d16c2ae67f4, ΕΛ 6b2a7b82d99b3176bd1d06ee): σε κάθε string με ακριβώς ένα `<div class="bgp bgp-ai"`, από εκεί ως `</section>\n</div>` (2 strings). ΜΟΝΟ αφού ο Πέτρος απαντήσει στην κάρτα για τα scroll (v9 = 11 στάσεις). Κίτρινη καρέκλα εκεί ΜΟΝΟ με ok του.
