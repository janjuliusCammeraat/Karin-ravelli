# Ravelli — karin-ravelli.nl

Statische boutique-site voor Ravelli, Langstraat 50, Wassenaar. Geen CMS of server nodig.
De site draait gratis op **Netlify** en komt op **https://karin-ravelli.nl**.

> Let op het verschil: de website is `karin-ravelli.nl` (**met** streepje),
> het e-mailadres is `karin@karinravelli.nl` (**zonder** streepje). Dat is zo bedoeld.

---

## Projectstructuur

```
/
├── index.html            ← homepage (hero, Over Karin, collectie, merken, contact)
├── kettingen.html        ← galerijpagina kettingen (met lightbox)
├── oorbellen.html        ← galerijpagina oorbellen (met lightbox)
├── tassen.html           ← galerijpagina tassen (met lightbox)
├── savr.html             ← productpagina SAVR persoonlijk alarm
├── bedankt.html          ← bevestiging na het contactformulier
├── build.js              ← zet de foto's als <img>-tags in de HTML (Netlify draait dit)
├── build.py              ← hetzelfde in Python, voor lokaal bouwen
├── netlify.toml          ← Netlify-instellingen
├── robots.txt · sitemap.xml ← voor Google
├── assets/img/           ← vaste foto's (hero, portret Karin, categorieteasers)
├── merken/               ← merklogo's — hier voeg je merken toe of verwijder je ze
├── kettingen/            ← kettingenfoto's
├── oorbellen/            ← oorbellenfoto's
├── tassen/               ← tassenfoto's
└── savr/                 ← SAVR-beelden
```

---

## Een foto toevoegen of weghalen

### Merklogo toevoegen
1. Zet de logoafbeelding in de map `merken/`
   - Gebruik een beschrijvende naam: `my-jewellery.png` → bijschrift wordt "My Jewellery"
   - **Geen spaties of `&` in de bestandsnaam** (gebruik streepjes)
   - Toegestane formaten: jpg, jpeg, png, webp, avif, gif
2. Ga naar **Publiceren** hieronder.

### Merklogo weghalen
1. Verwijder het bestand uit `merken/`
2. Ga naar **Publiceren** hieronder.

### Galerijfoto toevoegen (kettingen / oorbellen / tassen)
1. Zet de foto in de juiste map: `kettingen/`, `oorbellen/` of `tassen/`
   - Foto's worden op alfabetische volgorde getoond (`01.jpg`, `02.jpg`, …).
2. Ga naar **Publiceren** hieronder.

### Merkfoto's (van de websites van de merken)
Naast Karins eigen foto's staan er productfoto's van merken in de galerijen, met namen als
`merk-07-GAS-Bijoux.jpg`. Het merk in de bestandsnaam wordt de (onzichtbare) alt-tekst
"Ketting van GAS Bijoux"; een dubbel streepje wordt `&` (`Camps--Camps` → "Camps & Camps").
Van welke site elke foto komt staat in `fotos-bronnen.md` — werk dat bij als je er een toevoegt of weghaalt.

### Galerijfoto weghalen
1. Verwijder het bestand uit de juiste map.
2. Ga naar **Publiceren** hieronder.

> **Let op:** Netlify draait `node build.js` automatisch bij elke push.
> Je hoeft zelf nooit iets te bouwen.

---

## Publiceren

```bash
# 1. Foto in de juiste map zetten
# 2. Wijzigingen naar GitHub pushen:
git add .
git commit -m "foto toegevoegd: omschrijving"
git push
# 3. Klaar — Netlify bouwt en publiceert automatisch (duurt ~1 minuut)
```

---

## Lokale preview

Vereiste: Python 3 (staat al op de computer).

```bash
# Open een terminal in de projectmap en typ:
python build.py              # zet nieuwe foto's in de HTML
python -m http.server 8000
```

Ga daarna naar **http://localhost:8000** in je browser.
Stoppen: `Ctrl+C` in de terminal.

`python build.py` doet precies hetzelfde als `node build.js` op Netlify.

---

## Hosting: Netlify

- Repository: `github.com/janjuliusCammeraat/Karin-ravelli`, branch `main`
- Elke push naar `main` bouwt en publiceert automatisch (zie `netlify.toml`:
  build command `node build.js`, publish directory `.`)
- "Pretty URLs" staat aan: pagina's zijn bereikbaar zonder `.html` (bijv. `/kettingen`)
- Contactformulier loopt via Netlify Forms. Mailmelding instellen:
  Netlify → **Forms** → **Form notifications** → mail naar karin@karinravelli.nl

### Domein karin-ravelli.nl

- Geregistreerd bij **Hostinger**, op naam van Jan-Julius Cammeraat.
- De nameservers staan bij Hostinger op **Netlify DNS**:
  `dns1.p06.nsone.net`, `dns2.p06.nsone.net`, `dns3.p06.nsone.net`, `dns4.p06.nsone.net`
- Netlify beheert daardoor alle DNS-records en regelt HTTPS (Let's Encrypt) automatisch.
  DNS-records wijzigen doe je dus in **Netlify → Domains**, niet bij Hostinger.
- Bij Hostinger alleen de registratie zelf beheren (verlengen, eigenaargegevens).

> **Niet aankomen:** `karinravelli.nl` (zonder streepje) bij Hostnet — daar draait
> Karins mailbox. Die DNS blijft zoals hij is.

Canonical-links, Open Graph, JSON-LD, `sitemap.xml` en `robots.txt` staan al op
`https://karin-ravelli.nl`. Na het koppelen: sitemap indienen in Google Search Console.
