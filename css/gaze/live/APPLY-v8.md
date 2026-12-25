# Εκκρεμεί live: AI Productions v8 (22 Δεκ 21:55, αντικαθιστά v6 και v7)
Πηγή κειμένων: jsDelivr @d93aaf2494ce39e1a5355c8291558ae80fb9021d css/gaze/live/. sha256: page-en 8fede72ff049a751, page-el 1aef117103e308f9, cap-en 9d4fd606985ef89b, cap-el 134186fa25c76cfe.
Από tab /config/pages: φρέσκο GET /api/pages/by-collection-id/<id>, backup IndexedDB (pg_backup_22dec_gaze8_<cid>), PUT, νέο GET για έλεγχο.
1. AI Productions (EN 6b2a7bcf760b4d16c2ae67f4, ΕΛ 6b2a7b82d99b3176bd1d06ee): σε κάθε string με ακριβώς ένα `<div class="bgp bgp-ai"`, αντικατάσταση από εκεί ως το `</section>\n</div>` (2 strings).
2. Capabilities (EN 6af30969bf602e6c7fe88f35, ΕΛ 6b113e0940807b6e701ed915): από το τελευταίο `<style>` πριν το `<div id="how" class="gzw">` (περιέχει ΤΟ ΒΛΕΜΜΑ) ως το `</section></div>` με το cap-{en,el}.txt.
