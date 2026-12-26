# Τα Ξενία της Ελλάδας

Κώδικας και δεδομένα του https://xenia.papadeas.gr

- `xenia-db/xenia.json`: η βάση, με πηγή σε κάθε στοιχείο.
- `site/`: πρότυπο και πρόγραμμα που χτίζει το site.
- `public/`: ό,τι δημοσιεύεται. Παράγεται, δεν αλλάζει με το χέρι.

Χτίσιμο: `python3 site/build.py public` (μόνο Python 3). Τα `map.js`, `geo.json`, `base.json` και οι φάκελοι `photos/m/` και `photos/s/` μπαίνουν απευθείας στο `public/`.

Δημοσίευση: κάθε push στο `main` που αλλάζει το `public/` τρέχει το `.github/workflows/publish.yml`, που στέλνει τα αρχεία στο Cloudflare Worker `xenia-papadeas` (`publish/worker.js`). Δεν υπάρχει αποθηκευμένος κωδικός: ο Worker δέχεται μόνο την υπογεγραμμένη ταυτότητα αυτής της ροής. Αλλαγή στο ίδιο το `worker.js` θέλει χωριστή εγκατάσταση στο Cloudflare.
