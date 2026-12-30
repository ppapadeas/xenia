<p align="center">
  <a href="https://xenia.papadeas.gr"><img src="public/og.jpg" alt="Τα Ξενία της Ελλάδας: αφίσα με ένα κτίριο σε πιλοτή μπροστά σε κόκκινο ήλιο" width="100%"></a>
</p>

<h1 align="center">Τα Ξενία της Ελλάδας</h1>

<p align="center">
  Χάρτης, ιστορία και σημερινή κατάσταση των ξενοδοχείων του ΕΟΤ, σε ανοιχτή βάση δεδομένων με πηγές.
</p>

<p align="center">
  <a href="https://xenia.papadeas.gr"><b>xenia.papadeas.gr</b></a> ·
  <a href="#τα-δεδομένα">Δεδομένα</a> ·
  <a href="CONTRIBUTING.md">Συμβολή</a> ·
  <a href="#άδειες">Άδειες</a> ·
  <a href="#in-english">English</a>
</p>

<p align="center">
  <a href="https://github.com/ppapadeas/xenia/actions/workflows/publish.yml"><img src="https://github.com/ppapadeas/xenia/actions/workflows/publish.yml/badge.svg" alt="Κατάσταση δημοσίευσης"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/κώδικας-AGPL--3.0-1d3fa6" alt="Κώδικας: AGPL-3.0"></a>
  <a href="LICENSE-DATA"><img src="https://img.shields.io/badge/δεδομένα-ODbL--1.0-f2431d" alt="Δεδομένα: ODbL-1.0"></a>
</p>

Από τη δεκαετία του 1950 ο Ελληνικός Οργανισμός Τουρισμού έχτισε σε όλη τη χώρα ξενοδοχεία, μοτέλ και οδικούς σταθμούς με το όνομα **Ξενία**. Τα σχεδίασαν αρχιτέκτονες όπως ο Άρης Κωνσταντινίδης, και αρκετά είναι σήμερα χαρακτηρισμένα μνημεία. Άλλα λειτουργούν ακόμη, άλλα ερειπώνουν και μερικά δεν υπάρχουν πια.

Η τεκμηρίωσή τους είναι σκορπισμένη σε αρχεία, βιβλία, ΦΕΚ και εφημερίδες. Εδώ μαζεύεται σε ένα μέρος: πού είναι το καθένα, ποιος το σχεδίασε, τι απέγινε και από πού το ξέρουμε.

<a href="https://xenia.papadeas.gr"><img src="docs/xartis.webp" alt="Ο χάρτης της αρχικής σελίδας, με τα κτίρια χρωματισμένα ανά σημερινή κατάσταση και γραμμή χρόνου"></a>

<table>
  <tr>
    <td width="50%"><a href="https://xenia.papadeas.gr/platamonas/"><img src="docs/ktirio.webp" alt="Η σελίδα του Ξενία Πλαταμώνα"></a><br><b>Σελίδα για κάθε κτίριο</b><br>Ιστορικό, συντελεστές, φωτογραφίες, θέση και πηγές.</td>
    <td width="50%"><a href="https://xenia.papadeas.gr/#simera"><img src="docs/simera.webp" alt="Η σελίδα «Τι είναι σήμερα», με ένα τετράγωνο για κάθε κτίριο"></a><br><b>Τι είναι σήμερα</b><br>Πόσα λειτουργούν, πόσα μένουν κλειστά και σε ποιον ανήκουν.</td>
  </tr>
  <tr>
    <td width="50%"><a href="https://xenia.papadeas.gr/#lista"><img src="docs/lista.webp" alt="Η λίστα των κτιρίων ως πίνακας"></a><br><b>Λίστα με φίλτρα</b><br>Αναζήτηση ανά τόπο, αρχιτέκτονα, τύπο, έτος και χρήση.</td>
    <td width="50%"><a href="https://xenia.papadeas.gr/kalambaka/"><img src="docs/kalambaka.webp" alt="Η σελίδα του Ξενία Καλαμπάκας"></a><br><b>Από το σχέδιο ως το ερείπιο</b><br>Παλιές και νέες εικόνες, με δημιουργό και προέλευση.</td>
  </tr>
</table>

<sub>Φωτογραφίες στις εικόνες: Πλαταμώνας, Ανδρέας Γκανατσιος, 2018, <a href="https://creativecommons.org/licenses/by-sa/3.0/">CC BY-SA 3.0</a>. Καλαμπάκα, Charapouliou, 2017, <a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>. Χάρτης: © συνεισφέροντες <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>, ODbL, και GeoNames.</sub>

## Τα δεδομένα

Στις 30 Δεκεμβρίου 2026 η βάση έχει **90 Ξενία**, τα 88 με επιβεβαιωμένη θέση κτιρίου, πάνω από 2.000 στοιχεία, 116 πηγές και 275 φωτογραφίες. Συμπληρώνεται συνεχώς.

| Αρχείο | Για ποια δουλειά |
|---|---|
| [`xenia-db/xenia.json`](xenia-db/xenia.json) | Ολόκληρη η βάση, με όλες τις τιμές και τις πηγές τους |
| [`xenia.csv`](https://xenia.papadeas.gr/xenia.csv) | Θέσεις για λογιστικό φύλλο, π.χ. LibreOffice |
| [`xenia.geojson`](https://xenia.papadeas.gr/xenia.geojson) | Θέσεις για QGIS και χάρτες ιστού |
| [`xenia.kml`](https://xenia.papadeas.gr/xenia.kml) | Θέσεις για Google Earth και παρόμοιες εφαρμογές |

Κάθε στοιχείο είναι χωριστός ισχυρισμός, με τιμή, πηγή, ημερομηνία και βαθμό ελέγχου. **Όταν οι πηγές διαφωνούν, μένουν όλες οι τιμές.** Τα λίγα στοιχεία χωρίς συγκεκριμένη πηγή σημειώνονται, και μια θέση θεωρείται ακριβής μόνο όταν γράφει «ταυτισμένο κτίριο».

```python
import json

db = json.load(open("xenia-db/xenia.json", encoding="utf-8"))
for b in db["buildings"]:
    for a in b["fields"].get("architect", []):
        print(b["name"], a["value"], db["sources"].get(a["source"], {}).get("title"), sep=" | ")
```

Τα τουριστικά περίπτερα του ΕΟΤ είναι χωριστή κατηγορία, στο κλειδί `pavilions`, και δεν μετρούν στα Ξενία.

## Τρέξε το τοπικά

Χρειάζεται Python 3 και Node, χωρίς άλλα πακέτα.

```sh
git clone https://github.com/ppapadeas/xenia.git
cd xenia
python3 site/build.py public
python3 -m http.server -d public
```

Μετά άνοιξε το <http://localhost:8000>.

| Φάκελος | Τι έχει |
|---|---|
| `xenia-db/` | Η βάση δεδομένων |
| `site/` | Το πρότυπο της σελίδας και το πρόγραμμα που τη χτίζει. Λεπτομέρειες στο [`site/README.md`](site/README.md) |
| `public/` | Ό,τι δημοσιεύεται. Τα `index.html`, `buildings.json`, `meta.json` και τα αρχεία θέσεων παράγονται, δεν αλλάζουν με το χέρι |
| `publish/` | Η δημοσίευση στο xenia.papadeas.gr |
| `docs/` | Οι εικόνες αυτής της σελίδας |

<details>
<summary>Πώς δημοσιεύεται</summary>

Κάθε push στο `main` που αλλάζει το `public/` τρέχει το [`publish.yml`](.github/workflows/publish.yml), που στέλνει τα αρχεία στο Cloudflare Worker `xenia-papadeas` ([`publish/worker.js`](publish/worker.js)). Δεν υπάρχει αποθηκευμένος κωδικός: ο Worker δέχεται μόνο την υπογεγραμμένη ταυτότητα αυτής της ροής. Αλλαγή στο ίδιο το `worker.js` θέλει χωριστή εγκατάσταση στο Cloudflare.

</details>

## Βοήθησε

Ξέρεις κάτι που λείπει, έχεις παλιά φωτογραφία ή βρήκες λάθος; [Άνοιξε ένα issue](https://github.com/ppapadeas/xenia/issues/new) ή πάτησε «Βοήθησε» στη σελίδα του κτιρίου. Αρκεί η πληροφορία και η πηγή της. Οδηγίες στο [CONTRIBUTING.md](CONTRIBUTING.md).

## Άδειες

| Τι | Άδεια |
|---|---|
| Κώδικας, εμφάνιση και εικονίδιο | [GNU AGPL 3.0 ή νεότερη](LICENSE) |
| Βάση δεδομένων, αρχεία θέσεων και χάρτης (`xenia-db/` και τα `.json`, `.csv`, `.geojson`, `.kml` του `public/`) | [Open Database License 1.0](LICENSE-DATA) |
| Γράμματα (`public/fonts/`) | [SIL Open Font License 1.1](public/fonts/OFL.txt) |
| Φωτογραφίες και σχέδια (`public/photos/`) | **Δεν καλύπτονται από τις παραπάνω άδειες.** Ανήκουν στους δημιουργούς και στα αρχεία τους |

- **Αναφορά για τα δεδομένα:** «Τα Ξενία της Ελλάδας, Π. Παπαδέας, xenia.papadeas.gr, ODbL 1.0». Μέρος των θέσεων και ο χάρτης προέρχονται από το OpenStreetMap: «© συνεισφέροντες OpenStreetMap, ODbL». Οι οικισμοί του χάρτη έχουν και στοιχεία GeoNames, CC BY 4.0.
- **ΚΑΕΚ και στοιχεία κτηματολογίου:** «Πηγή δεδομένων: Ν.Π.Δ.Δ. ΕΛΛΗΝΙΚΟ ΚΤΗΜΑΤΟΛΟΓΙΟ».
- **Φωτογραφίες:** ο δημιουργός, η προέλευση και η άδεια της καθεμιάς, όπου είναι γνωστά, είναι στο [`site/photos.json`](site/photos.json). Κάποιες έχουν άδεια Creative Commons. Για τις υπόλοιπες, απευθύνσου στον κάτοχό τους πριν τις χρησιμοποιήσεις. Αν σου ανήκει κάποια και θέλεις διόρθωση ή αφαίρεση, άνοιξε ένα issue.

Για εργασία ή δημοσίευση, το κουμπί «Cite this repository» του GitHub δίνει έτοιμη αναφορά από το [`CITATION.cff`](CITATION.cff).

Ανεξάρτητη τεκμηρίωση. Δεν συνδέεται με τον ΕΟΤ, με ξενοδοχεία που λειτουργούν ως Ξενία ή με την έκθεση Xenia. Το εικονίδιο είναι νέο σχέδιο, όχι ιστορικό σήμα των Ξενία.

## In English

**Xenia** were the hotels, motels and roadside stations built across Greece by the Greek National Tourism Organisation from the 1950s onwards, a landmark of Greek post-war modernism. Architects such as Aris Konstantinidis designed them. Some still operate, many are derelict, a few are gone.

This repository holds the open database and the source code of [xenia.papadeas.gr](https://xenia.papadeas.gr): location, architects, dates, history and present condition of each building, with sources recorded claim by claim. Where sources disagree, every value is kept. The site and the data are in Greek.

- **Data:** [full database (JSON)](xenia-db/xenia.json), and locations as [CSV](https://xenia.papadeas.gr/xenia.csv), [GeoJSON](https://xenia.papadeas.gr/xenia.geojson) and [KML](https://xenia.papadeas.gr/xenia.kml).
- **Licences:** code under [AGPL-3.0-or-later](LICENSE), data under [ODbL 1.0](LICENSE-DATA). Photographs and drawings are **not** covered. They belong to their creators and archives, credited in [`site/photos.json`](site/photos.json).
- **Contributing:** corrections, sources and old photographs are welcome in English too. [Open an issue](https://github.com/ppapadeas/xenia/issues/new).
