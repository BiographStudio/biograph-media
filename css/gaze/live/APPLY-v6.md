# Εκκρεμεί live: AI Productions v6 (22 Δεκ)
Από tab /config/pages: για κάθε σελίδα φρέσκο GET /api/pages/by-collection-id/<id>, backup στο IndexedDB (pg_backup_22dec_gaze6_<cid>),
σε κάθε string που έχει ακριβώς ένα `<div class="bgp bgp-ai"`: αντικατάσταση από εκεί ως το `</section>\n</div>` με το css/gaze/live/page-{en,el}.txt (2 strings ανά σελίδα), PUT, νέο GET για έλεγχο.
EN 6b2a7bcf760b4d16c2ae67f4 · ΕΛ 6b2a7b82d99b3176bd1d06ee. Τα Capabilities ΔΕΝ αλλάζουν.
