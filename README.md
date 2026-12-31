# Orthodox Prayers

[![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/mdws-org/orthodoxprayers/badge)](https://scorecard.dev/viewer/?uri=github.com/mdws-org/orthodoxprayers)

An Orthodox prayer book for the browser. The pages are set like the printed
books: black and red, drop caps, an ornament bar at the head of each page. The
site works offline after the first visit, and it installs to a phone home
screen as a standalone app.

Live at https://orthodoxprayers.net

## Contents

- Morning Prayer of St. Philaret of Moscow
- Prayer at Daybreak of Elder Sophrony
- The Commemoration of the Living and the Dead, read at the end of the rule
- Short Prayers of the Hours for home use
- Prayers at the table, before and after each meal
- The common prayers of the Usual Beginning, given in full
- The whole evening rule, the order of prayers before sleep
- The Evening Prayer of St. Macarius the Great, and the prayer of
  St. John of Damascus before sleep
- The Order of Compline, with the troparia for each evening of the week
- The Three Canons: of Repentance, to the Theotokos, and to the Guardian
  Angel
- The Canon and Prayers in Preparation for Holy Communion, and the Prayers
  of Thanksgiving after it
- The Psalter, in twenty kathismata, with a pointer to the kathisma appointed
  for the current day of the month

## Running it locally

The site is static HTML, CSS, and JavaScript. There is no build step and there
are no dependencies. To work on it, serve the repository root over HTTP:

    python3 -m http.server 8000

Then open http://localhost:8000/.

Serve the files over HTTP rather than opening them directly. The service worker
and the web app manifest do not load from `file://` URLs.

## Layout

`prayers.css` holds the type, the color, and the two themes.

`theme.js` applies the stored theme before the first paint. It loads
synchronously in the document head, so the page must never flash the wrong
theme.

`app.js` handles theme cycling, the small-caps run-in after each drop cap,
ornament rotation, and service worker registration.

`sw.js` caches the site for offline use. After you change a page or any
cached file, run `python3 scripts/check_precache.py --write`: it lists every
page in the precache and raises `VERSION` when a cached file changed, or
returning visitors keep the old copy. The same script without `--write` runs
in CI and fails when either is out of date.

`scripts/build_pages.py` rebuilds the pages set from the prayer book (the evening rule, the Communion pages, Compline and the Three Canons) from `scripts/pg34981.txt`, and the Typika from `scripts/obednitsa.txt` and `scripts/hapgood.txt`, then adds the glossary notes, the Communion page links and the link preview tags. Edit those pages through the scripts, not by hand, or the next rebuild overwrites the edit. A rebuild ends by writing the precache list and `VERSION` in `sw.js`; then run the `scripts/check_*.py` checks, which CI also runs.

`art/bars/` holds the ornament bars. The site picks one per day from the date.

`card-1.png` is the image a shared link to any page shows. `scripts/add_card_tags.py` writes the Open Graph and Twitter card tags into every page's head, with the title, description and address read from the page itself; run it after adding a page or changing a page's `<h1>` or description. The card's source is `scripts/card.html`, which says how to render it. A changed card gets a new file name, set in `scripts/add_card_tags.py`.

`_headers` sets the Cloudflare Pages caching and security headers. The content
security policy allows no inline script, so all JavaScript must live in an
external file.

## Deployment

Cloudflare Pages builds from `main`. There is no build command, and the output
directory is the repository root.

If a change does not appear after a deploy, check that `VERSION` in `sw.js`
was raised, then purge the changed paths at the edge. Missing paths answer 404
with `Cache-Control: no-store` (checked 2026-10-18), so the edge does not keep a
404 past a deploy. On a version bump the service worker fetches every precached
file with the version in its query and the browser cache skipped, so it installs
this deploy's files even where a browser or the edge holds an older copy.
`scripts/check_sw_install.mjs` checks that in CI.

## Texts and art

The Typika is set from a printed booklet, "Obednitsa: The Reader's Service",
undated and published without a copyright notice before 1978, transcribed in
`scripts/obednitsa.txt`. Its Beatitudes and Psalm 33 follow the Revised
Standard Version, still in copyright, and the page sets those two passages
from Isabel Hapgood's Service Book of the Holy Orthodox-Catholic Apostolic
Church (1906), public domain, in `scripts/hapgood.txt`.

The Psalter of St Seraphim Orthodox Cathedral, Dallas, Texas (Orthodox Church
in America); portions translated by +DMITRI, Archbishop of Dallas and the
South. © 2004–2005 St Seraphim Orthodox Cathedral.

The ornament bars come from the Orthodox Illustration Project. The small cross at the head
and foot of each page (`art/icons/cross-pattee.svg`) is the U+2720 glyph of the
Ponomar font, © The Ponomar Project Authors, under the SIL Open Font License
1.1 (`art/icons/OFL-Ponomar.txt`). The leaf that brackets an optional passage
(`art/icons/leaf.svg`) is the U+2766 glyph of EB Garamond, © The EB Garamond
Project Authors, under the same license.

## License

The code (the HTML structure, CSS, JavaScript and the scripts in `scripts/`)
is under the MIT License in `LICENSE`. It does not cover the texts, the
ornament bars, the fonts or `vendor/justif` (MIT, © Lyall Cooper, its own
`LICENSE`): those remain under the rights of their respective holders, listed
above.
