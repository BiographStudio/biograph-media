# Ταχύτητα κινητού (25 Δεκ 2026)
- page-css/: κανόνες που ισχύουν μόνο σε ένα project. Βγήκαν από το Custom CSS και ζουν στην αρχή του πρώτου style, στο πρώτο code block κάθε σελίδας (EN + ΕΛ).
- cut.js: βγάζει τους ίδιους κανόνες από το LESS του Custom CSS. build.js / split.js: το ίδιο στο compiled CSS. cmp.js: σύγκριση computed styles πριν/μετά.
- Νέα διόρθωση σε αυτά τα projects: στο αντίστοιχο page-css ΚΑΙ στη σελίδα. Κανόνας στο Custom CSS με ίδιο specificity χάνει από το style της σελίδας.
