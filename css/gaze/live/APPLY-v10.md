# Εκκρεμεί live: Capabilities v10 (23 Δεκ, αντικαθιστά v9 ΜΟΝΟ για τα Capabilities)
v10 = v9 (μαύρο, κίτρινη καρέκλα, νέα icons) + έξοδος χωρίς σκάλωμα (exit.css).
1. Tab /config/pages. Φρέσκο GET /api/pages/by-collection-id/<id>: EN 6af30969bf602e6c7fe88f35, ΕΛ 6b113e0940807b6e701ed915. Backup IndexedDB ccfiles/f: pg_backup_23dec_cap10_<cid>.
2. Σε κάθε string (html + wysiwyg.source) με `<div id="how" class="gzw">`: patch(html, cap-{en,el}.txt, exit.css) από apply10.js. Πετάει σφάλμα αν λείπει κάποιο σημείο.
3. Έλεγξε ότι όλα τα media δίνουν 200 (jsDelivr βγάζει 429 πού και πού). PUT με X-CSRF-Token, νέο GET, έλεγχος live σε κινητό και desktop.
Αιτία σκαλώματος: scroll-snap mandatory ως «exit 18%», δηλαδή και μετά την τελευταία στάση. Desktop: proximity παντού και στάσεις ανά 40svh, ένα κλικ ρόδας (100px) γύριζε πίσω.
ΕΚΚΡΕΜΕΙ στη σελίδα AI Productions (desktop): ίδιο θέμα, ένα κλικ ρόδας δεν αρκεί για την επόμενη στάση. Λύση: 160px ανά στάση σε >=768px, όπως εδώ.
Δοκιμές: css/gaze/test/ (ch.js αφή, dk.js ρόδα, wk.py WebKitGTK).

## Μενού 01 «Πέμπτη γραμμή» (ο Πέτρος το διάλεξε 23 Δεκ 01:08)
Custom CSS: backup css_backup_23dec_menu5_pre, αντικατάσταση ΟΛΟΚΛΗΡΟΥ του block «ΜΕΝΟΥ: AI PRODUCTIONS ΚΑΤΩ ΑΠΟ ΤΟ CAPABILITIES» (= menu.txt) με menu5.txt. Τα links μένουν στις θέσεις 25–26. Μετά το save: html bg #0B0B0B. Δοκιμασμένο πάνω στο live μενού EN+ΕΛ σε 390 έως 1920.
