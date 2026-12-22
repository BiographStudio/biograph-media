# Εκκρεμεί live: AI Productions v7 (22 Δεκ, αντικαθιστά το v6)
Πηγή κειμένων: jsDelivr @83b84e30769c7fde2828b03f0cc91192132ee3b1 css/gaze/live/. sha256: page-en f78c5f7f518bb84b, page-el 5d728f165f61b825, cap-en f36c42fa3ccc77f8, cap-el 46f56d27c4e6a689.
Από tab /config/pages: φρέσκο GET /api/pages/by-collection-id/<id>, backup IndexedDB (pg_backup_22dec_gaze7_<cid>), PUT, νέο GET για έλεγχο.
1. AI Productions (EN 6b2a7bcf760b4d16c2ae67f4, ΕΛ 6b2a7b82d99b3176bd1d06ee): σε κάθε string με ακριβώς ένα `<div class="bgp bgp-ai"`, αντικατάσταση από εκεί ως το `</section>\n</div>` (2 strings).
2. Capabilities (EN 6af30969bf602e6c7fe88f35, ΕΛ 6b113e0940807b6e701ed915): από το τελευταίο `<style>` πριν το `<div id="how" class="gzw">` (περιέχει ΤΟ ΒΛΕΜΜΑ) ως το `</section></div>` με το cap-{en,el}.txt.
