# CLAUDE.md — Ravelli website (karin-ravelli.nl)

## Wat is dit project?

Statische one-page boutique-site voor **Ravelli**, Langstraat 50, 2242 KN Wassenaar.
Eigenaar: Karin Ravelli (niet technisch). Beheerder: Jan Julius Cammeraat.
Vervangt een betaalde WordPress.com-site (karinravelli.online).
Hosting: **Netlify** (gratis). Domein: **`karin-ravelli.nl`** (met streepje) — geregistreerd bij Hostinger op naam van Jan-Julius, NS op Netlify DNS (`dns1-4.p06.nsone.net`).

---

## Huidige projectstatus (sessie 2026-07-28)

De site is **LIVE op Netlify**: https://karinravelli.netlify.app
- GitHub: github.com/janjuliusCammeraat/Karin-ravelli (branch `main`)
- Elke `git push` bouwt automatisch via `netlify.toml` (command `node build.js`, publish `.`)
- Netlify "Pretty URLs" staat aan → pagina's zonder `.html` (bijv. `/savr`, `/kettingen`)
- **Definitief domein: `https://karin-ravelli.nl`** (met streepje; besluit 2026-12-13). Canonical/OG/JSON-LD/sitemap/robots
  staan hier al op, met nette URL's zonder `.html` (`/kettingen`, `/savr`). Gekocht bij Hostinger, nameservers op
  Netlify DNS — DNS-records beheer je in Netlify, niet bij Hostinger. Zie README.md.
- E-mail blijft `karin@karinravelli.nl` (**zonder** streepje) — `karinravelli.nl` bij Hostnet (mail + shop) niet aanraken.

> Geschiedenis domeinplan: karin-ravelli.nl (Cloudflare) → karinravelli.nl → karinravelli.online → **karin-ravelli.nl op Netlify** (definitief).
> Hosting is Netlify; Cloudflare Pages is niet meer aan de orde.

---

## Bestandsstructuur

```
/
├── index.html            ← homepage (hero, Over Karin, collectie, merken, contact)
├── kettingen.html        ← galerijpagina met lightbox (6 foto's)
├── oorbellen.html        ← galerijpagina met lightbox (12 foto's)
├── tassen.html           ← galerijpagina met lightbox (3 foto's)
├── savr.html             ← SAVR productpagina (GEEN build.js-galerij; vaste content)
├── bedankt.html          ← bevestigingspagina na verzenden contactformulier (noindex)
├── privacy.html          ← privacyverklaring (contactformulier, Netlify, bewaartermijn)
├── 404.html              ← 'pagina niet gevonden' (Netlify gebruikt hem vanzelf; ALLE links absoluut, /…)
├── favicon.ico · favicon-48/96/192/512.png · apple-touch-icon.png ← favicons ([ravelli]-logo)
├── netlify.toml          ← Netlify build-config (command node build.js, publish .)
├── robots.txt · sitemap.xml ← lokale SEO
├── build.js              ← Node.js builder — schrijft <img>-tags in HTML (draait op Netlify)
├── build.py              ← identieke Python-port, voor lokaal bouwen (Node ontbreekt hier)
├── CLAUDE.md             ← dit bestand
├── README.md             ← Nederlandstalige handleiding voor Karin/beheerder
├── fotos-bronnen.md      ← herkomst van elke merkfoto (merk-NN-*.jpg) in de galerijen
├── CLAUDE-CODE-PROMPT.md ← de oorspronkelijke opdrachtprompt (bewaar dit)
│
├── assets/img/           ← vaste foto's (nooit automatisch overschreven)
│   ├── hero.jpg          ← hero sectie (68 KB)
│   ├── karin-portret.jpg ← Over Karin sectie, 900×850px (139 KB)
│   ├── kettingen.jpg     ← teaser op homepage (79 KB)
│   ├── oorbellen.jpg     ← teaser op homepage (126 KB)
│   └── tassen.jpg        ← teaser op homepage (122 KB)
│
├── merken/               ← 25 merklogo's (PNG/JPG/WebP) — DOOR KARIN BEWERKT (web-veilige namen!)
├── savr/                 ← SAVR-beelden: logo + 5 kleuren (officiële mysavr.nl-foto's)
├── kettingen/            ← 6 foto's (01.jpg t/m 06.jpg) — DOOR KARIN BEWERKT
├── oorbellen/            ← 12 foto's (01.jpg t/m 12.jpg) — DOOR KARIN BEWERKT
├── tassen/               ← 3 foto's (01.jpg t/m 03.jpg) — DOOR KARIN BEWERKT
│
└── backup/               ← lokale backups (niet deployen, staat in .gitignore)
```

---

## Hoe build.js werkt

`node build.js` doet vier dingen:

1. Scant `/merken/` → injecteert per logo een
   `<figure class="merk"><div class="merk-tile"><img alt=""></div><figcaption>Merknaam</figcaption></figure>`
   in `index.html` tussen `<!--BUILD:MERKEN-->` en `<!--/BUILD:MERKEN-->`.
   De merknaam (uit de bestandsnaam) staat klein en gedempt onder het logo; `alt` is leeg omdat
   de figcaption de naam al geeft.

2. Scant `/kettingen/` → injecteert `<div class="foto-tile"><img ...></div>` in `kettingen.html`
   tussen `<!--BUILD:GALERIJ-->` en `<!--/BUILD:GALERIJ-->`

3. Idem voor `/oorbellen/` → `oorbellen.html` en `/tassen/` → `tassen.html`

4. Vervangt `<span class="build-year">XXXX</span>` met het huidige jaar in alle pagina's
   (ook savr, bedankt, privacy en 404). Namen met `&` worden als `&amp;` in de HTML gezet (`esc`).

**Galerijen: `object-fit: cover`** (bijgesneden, gelijke verhouding 4:3)

**Bestandsnamen → alt-tekst:**
- Karins eigen foto's `01.jpg`, `02.jpg` … → alt "Ketting 1" (op volgorde)
- Merkfoto's `merk-NN-Merknaam.jpg` → alt "Ketting van Merknaam" / "Oorbellen van …" / "Tas van …".
  Ze sorteren ná Karins foto's (letters na cijfers). Herkomst staat in `fotos-bronnen.md`.
- Dubbel streepje wordt `&`: `camps--camps.png` → "Camps & Camps" (ook op de merkenwand)
**Merkenmuur: `object-fit: contain` op witte tegel** (logo nooit bijsnijden!)

Op Netlify draait `node build.js` automatisch als build-command.
Lokaal (Node.js niet geïnstalleerd): draai `python build.py` — identiek resultaat.

---

## Lokale preview

```bash
python -m http.server 8000
# Ga naar http://localhost:8000
```

---

## Design systeem

```css
--ivory:    #FAF6EF  /* achtergrond */
--sand:     #F1E8D9  /* secties Over Karin, Contact */
--espresso: #2A2420  /* dark: header, merken-sectie, footer */
--muted:    #6E645A  /* bodytekst, subteksten */
--brass:    #A8854E  /* accenten */
--brass-dark:#8A6C3B /* hover states */
--line:     #DDD1BD  /* borders */
```

Fonts: **Fraunces** (display/koppen) + **Jost** (body), geladen via Google Fonts.
Reveal-animaties: IntersectionObserver met `.reveal` / `.reveal.in` classes.
Lightbox: vanilla JS, progressive enhancement (werkt ook zonder JS: foto's zijn statisch).

---

## Contactgegevens (correct, overal hetzelfde)

- E-mail:     karin@karinravelli.nl   ← LET OP: karinravelli.nl, NIET karin-ravelli.nl
- Tel:        +31 (0)70 737 13 16
- Mobiel:     +31 (0)6 15 21 15 05
- WhatsApp:   https://wa.me/31615211505
- Instagram:  https://www.instagram.com/karinravelli/
- Facebook:   https://www.facebook.com/p/Ravelli-Wassenaar-100063781293533/
- Adres:      Langstraat 50, 2242 KN Wassenaar
- Openingstijden: ma 13:00–17:30 · di–vr 10:00–17:30 · za 10:00–17:00 · zo gesloten

---

## Hoe Karin foto's beheert (workflow)

1. Foto in de juiste map zetten (`/merken/`, `/kettingen/`, `/oorbellen/` of `/tassen/`)
2. `git add . && git commit -m "foto toegevoegd" && git push`
3. Netlify draait `node build.js` automatisch en deployt

Karin hoeft Node.js NIET lokaal te installeren.

---

## Wat gedaan in sessie 2026-06-02

### Sessie 1 — Basissite
- index.html gebouwd (hero, Over Karin, collectie-teasers, merkenmuur, contact)
- Alle foto's gedownload van karinravelli.online naar lokale mappen
- kettingen.png (833 KB) gecomprimeerd → kettingen.jpg (79 KB)
- karin-portret.jpg herschaald naar 900×850px (139 KB)
- 17 merklogo's gedownload naar /merken/
- build.js geschreven (Node.js)
- README.md geschreven (NL)

### Sessie 1 — Uitbreiding (CLAUDE-CODE-PROMPT.md)
- kettingen.html, oorbellen.html, tassen.html aangemaakt (galeriij + lightbox)
- 6 kettingen-, 12 oorbellen-, 3 tassen-foto's gedownload
- Over Karin-sectie: echte tekst van Karin, portretfoto, verplaatst naar positie 2
- WhatsApp-knop toegevoegd aan contactsectie
- OG-tags en favicon (SVG, R in brass)
- Homepage-volgorde: Hero → Over Karin → Collectie → Merken → Contact
- E-mail gecorrigeerd: karin@karinravelli.nl (was karin@karin-ravelli.nl)

### Sessie 1 — Statische HTML (laatste opdracht)
- Galerijen en merkenmuur omgezet van client-side JS naar statische HTML
- build.js injecteert nu <img>-tags direct in HTML via <!--BUILD:X--> markers
- Lightbox is nu "progressive enhancement": koppelt handlers aan bestaande statische tiles
- Footer-jaar is statisch (<span class="build-year">2026</span>)
- Losse *-data.js bestanden zijn overbodig (niet meer ingeladen)

---

## Wat gedaan in sessie 2026-07-28

- Live gezet op **Netlify** (`netlify.toml` toegevoegd); git + GitHub waren al klaar
- **Merken bijgewerkt** → 25 merken. Verwijderd: Mur, Nunoo, Nyka. Toegevoegd: BACS, BIBA, Loffs, NUNUBCN, Barong Barong, Carmen, Janette Marie, Piti Cuiti, Rose & Camellia, Sunny Cords, melé beach. Bestandsnamen met spaties/`&` web-veilig gemaakt (geen spaties/`&` in `/merken/`!). Verwisseling rechtgezet: `rose-c.png` bleek Rose & Camellia (→ `rose-camellia.png`), `images.jpg` bleek melé beach (→ `mele-beach.jpg`)
- **Lokale SEO**: `JewelryStore` structured data (JSON-LD) in index.html + `robots.txt` + `sitemap.xml`
- **SAVR-pagina** gebouwd: `savr.html` (persoonlijk alarm, product van mysavr.nl dat Ravelli verkoopt, €39,95). Eigen pagina met hero, verhaal, 5 kleuren, "hoe het werkt", verkoop-CTA. SAVR toegevoegd aan het menu op alle pagina's + in sitemap. Beelden in `/savr/` (officiële mysavr.nl-foto's)

## Wat gedaan in sessie 2026-09-13

- **Domein blijkt al van Karin**: `karinravelli.nl` staat geregistreerd bij **Hostnet**
  (NS `ns01/ns02.hostnet.nl`), met daar ook haar mailbox (MX → `mailpod13...hostnet.nl`)
  en een webshop op **Mijnwebwinkel** (A → 77.111.243.43). Er hoeft dus niets gekocht te worden.
  → Bij het omzetten naar Netlify: **nameservers bij Hostnet laten** en alleen het A-record +
  `www` verzetten, anders ligt `karin@karinravelli.nl` eruit.
  → Openstaande vraag aan Karin: blijft de Mijnwebwinkel-shop bestaan (dan naar `shop.karinravelli.nl`)
  en mag `karinravelli.online` opgezegd worden? Uitleg voor haar staat in
  `Documents\Karin-vragen-website-en-domein.docx`.
- **Contactformulier** gebouwd via Netlify Forms (honeypot tegen spam, werkt zonder JS),
  met eigen bevestigingspagina `bedankt.html` (`action="/bedankt"`).
  → Nog te doen in Netlify: *Forms → Form notifications* → mail naar karin@karinravelli.nl
- **Google Maps-kaartje** in de contactsectie (keyless embed, geen API-sleutel nodig)
- **Opgeruimd**: `*-data.js` (4×) en `assets/img/over-ons.jpg` verwijderd
- **`build.py` toegevoegd** — exacte Python-port van build.js. Node staat lokaal niet
  geïnstalleerd, waardoor `index.html` in de repo sinds juli de **oude merkenlijst** (17 logo's,
  incl. de verwijderde mur/nunoo/nyka) bevatte. Live klopte het altijd, want Netlify draait
  build.js bij elke deploy — alleen de lokale preview liep achter. Nu opnieuw gebouwd: 25 merken,
  lokaal identiek aan live.
- **Scroll-fix** op alle 5 pagina's: `overflow-x:hidden` op `body` maakte van body een eigen
  scroll-container, wat botste met `scroll-behavior:smooth` op `html` → schokkerig/springend
  scrollen. Nu `overflow-x:clip` op html én body. Plus `will-change` opgeruimd na de reveal
  en een `prefers-reduced-motion`-blok.
- UTF-8 BOM uit de HTML-bestanden verdwenen (bijeffect, onschadelijk)

## Wat gedaan in sessie 2026-12-13

- Definitief domein vastgesteld: **`karin-ravelli.nl`**. Canonical, og:url, og:image, JSON-LD, `sitemap.xml`
  en `robots.txt` daarop gezet, met URL's zonder `.html` (Pretty URLs). Oude `*.netlify.app`-adressen weg.
- Gecontroleerd: merkenwand en galerijen staan als statische `<img>`-tags in de HTML (build.js), niet via JS.
- README.md herschreven voor Netlify + karin-ravelli.nl (was nog Cloudflare Pages + oude data.js-structuur).

- **Merkfoto's in de galerijen** (toestemming van de merken): 20 kettingen, 20 oorbellen, 8 tassen
  van de officiële merksites, 1200×900, < 200 KB, op 4:3 gezet met de eigen achtergrondkleur.
  Bron per foto in `fotos-bronnen.md`. Logo's hernoemd: `camps--camps.png`, `cara-carmen.jpg`.
  Niet hernoemd (logo op merksite wijkt af): `coco.jpeg` (Meet Coco), `franck.png` (Franck Herval).

## Wat gedaan in sessie 2026-12-14

- **SEO "Karin Ravelli"**: titels (`Karin Ravelli — Sieraden, tassen & accessoires in Wassenaar`,
  subpagina's `Kettingen — Karin Ravelli Wassenaar` enz.), meta descriptions, `og:site_name`
  (+ `og:description` op de galerijpagina's), JSON-LD `name: "Karin Ravelli"`, `alternateName: "Ravelli"`.
  Zichtbaar op de homepage: hero-tekst ("persoonlijk uitgekozen door Karin Ravelli") en footer
  "© 2026 Karin Ravelli" op alle pagina's. Het logo in de header blijft "Ravelli".
- **Favicons** uit `karin-ravelli-favicons.zip` in de root gezet; inline SVG-favicon overal vervangen
  door `/favicon.ico` + PNG's + `apple-touch-icon`. De zip zelf staat niet in git (`*.zip` in .gitignore).
- **404.html** en **privacy.html** gemaakt. Privacylink in de footer van alle pagina's en klein onder
  het contactformulier. Privacy staat in de sitemap.
- **Google Maps pas na klik**: placeholder met "Kaart tonen" + link "Open in Google Maps"; het iframe
  wordt pas door JS ingevoegd na de klik (zonder JS blijft alleen de link over). Geen Google-cookies vooraf.
- **Merkenwand**: merknaam klein onder elk logo (Jost 300, ivoor op 60%). Getest: alle 25 namen passen
  op één regel, ook op 320 px breed.
- **Facebook** "Ravelli Wassenaar" (bevestigd door Jan-Julius) toegevoegd aan `sameAs` in de JSON-LD en
  in de footer van alle pagina's: Instagram · Facebook · Privacyverklaring.
- **Contactsectie homepage**: tekstlink "Instagram →" vervangen door een knop `.btn-ig` (zelfde vorm als
  `.btn-wa`, Instagram-kleurverloop). Beide knoppen in `.social-btns` (flex-wrap: naast elkaar, op smal
  scherm onder elkaar). Hover-kleur via `.contact .btn-…:hover`, anders wint `.contact a:hover`.

## Openstaande punten / te doen

- [ ] **privacy.html nakijken**: bedrijfsnaam staat als `[Karin Ravelli Fashion Accessories BV — CHECK]`;
      bewaartermijn is gezet op 12 maanden → afstemmen met Karin, en dan ook echt oude
      inzendingen in Netlify (Forms) verwijderen.
- [ ] Merknamen checken met Karin: "Coco" (Meet Coco), "Franck" (Franck Herval), en ook
      "Rose Camellia" (logo zegt Rose & Camellia → `rose--camellia.png`), "Mele Beach" (melé beach), "Gas"

- [ ] **`karin-ravelli.nl` controleren**: gekocht (Hostinger) en NS op Netlify DNS; nagaan of het domein resolvet en HTTPS actief is.
      URL's in de HTML staan al goed (sessie 2026-12-13). `karinravelli.nl` (mail + shop bij Hostnet) blijft ongemoeid.
      Daarna: `karinravelli.online` (WordPress.com) opzeggen of laten doorsturen naar karin-ravelli.nl
- [ ] **Google Bedrijfsprofiel** aanmaken (business.google.com) → Ravelli op Google Maps. Daarna sitemap indienen in Google Search Console
- [ ] Betere foto's plaatsen als Karin die aanlevert (merken/galerij zijn nu WhatsApp-kwaliteit)
- [ ] Eigen SAVR-foto's als Karin die heeft (nu officiële mysavr.nl-beelden)
- [ ] E-mailnotificatie voor het contactformulier aanzetten in Netlify (Forms → notifications)
- [ ] Node.js installeren als je build.js lokaal wilt draaien — niet nodig, `python build.py` doet hetzelfde

---

## PowerShell-build (verouderd — gebruik `python build.py`)

> **Let op:** dit blok heeft een fout in `To-Label`: het forceert alles na de eerste letter naar
> kleine letters, dus `BACS.png` wordt "Bacs" en `NUNUBCN.png` wordt "Nunubcn" — afwijkend van
> wat build.js op Netlify genereert. Gebruik `python build.py`; die is een exacte port.

Kopieer dit blok in een PowerShell-terminal in de projectmap:

```powershell
$base = "C:\Users\jan-j\Documents\Karin"
$EXT  = @('.jpg','.jpeg','.png','.webp','.avif','.gif')
$YEAR = (Get-Date).Year.ToString()

function Get-Images($folder) {
  Get-ChildItem (Join-Path $base $folder) |
    Where-Object { $EXT -contains $_.Extension.ToLower() } |
    Sort-Object Name | Select-Object -ExpandProperty Name
}
function To-Label($stem) {
  $words = $stem -split '[-_]+'
  ($words | ForEach-Object { $_.Substring(0,1).ToUpper() + $_.Substring(1).ToLower() }) -join ' '
}
function Inject-Marker($html, $marker, $content) {
  $pattern = "(?s)<!--BUILD:$marker-->.*?<!--/BUILD:$marker-->"
  $replacement = "<!--BUILD:$marker-->`n$content`n<!--/BUILD:$marker-->"
  [regex]::Replace($html, $pattern, $replacement)
}
function Set-Year($html) { $html -replace '(<span class="build-year">)\d*(</span>)', "`${1}${YEAR}`$2" }

$merken = Get-Images 'merken'
$merkenTiles = ($merken | ForEach-Object {
  $name = To-Label ([System.IO.Path]::GetFileNameWithoutExtension($_))
  "  <div class=`"merk-tile`">`n    <img src=`"merken/$_`" alt=`"$name`" loading=`"lazy`">`n  </div>"
}) -join "`n"
$html = [System.IO.File]::ReadAllText("$base\index.html", [System.Text.Encoding]::UTF8)
$html = Inject-Marker $html 'MERKEN' $merkenTiles
$html = Set-Year $html
[System.IO.File]::WriteAllText("$base\index.html", $html, [System.Text.Encoding]::UTF8)
Write-Output "index.html -- $($merken.Count) merken"

$galleries = @(
  @{folder='kettingen'; file='kettingen.html'; label='Ketting'},
  @{folder='oorbellen'; file='oorbellen.html'; label='Oorbel'},
  @{folder='tassen';    file='tassen.html';    label='Tas'}
)
foreach ($g in $galleries) {
  $photos = Get-Images $g.folder; $i = 1
  $tiles = ($photos | ForEach-Object {
    $n = $i++
    "  <div class=`"foto-tile`" tabindex=`"0`" role=`"button`" aria-label=`"Open foto $n`">`n    <img src=`"$($g.folder)/$_`" alt=`"$($g.label) $n`" loading=`"lazy`">`n  </div>"
  }) -join "`n"
  $html = [System.IO.File]::ReadAllText("$base\$($g.file)", [System.Text.Encoding]::UTF8)
  $html = Inject-Marker $html 'GALERIJ' $tiles
  $html = Set-Year $html
  [System.IO.File]::WriteAllText("$base\$($g.file)", $html, [System.Text.Encoding]::UTF8)
  Write-Output "$($g.file) -- $($photos.Count) foto's"
}
```