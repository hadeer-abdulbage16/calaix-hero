# Calaix AI: Arabic homepage redesign (demo)

A single-file, right-to-left Arabic homepage in Cairo. Open `index.html` by double-clicking. The only external asset is the Google font (Tahoma is the fallback offline).

## Add the product screenshot first



    python3 add-screenshot.py              # downloads the Arabic dashboard from staging
    python3 add-screenshot.py my-shot.png  # or embed your own

Until then the hero shows a labelled empty frame. `screenshots/` were taken in that state.

## Before / after

| | Before (from the project brief) | After (measured, empty screenshot frame) |
|---|---|---|
| Sections | 16 | 6 |
| Desktop height | about 20,000px | about 3,900px at 1440px |
| Hero | 1,544px | about 760px including header |
| Header call to action | none | yes |
| Primary button labels | six different labels across the page | one: احجز عرضاً تنفيذياً |

## What changed and why

- Six sections: hero, four systems, results, Nexa, testimonials, final call to action. Industries, regions, blog, affiliate programme and legal pages are footer links.
- The headline names one journey, patient appointment to ZATCA invoice, for clinic decision makers. The supporting line covers enterprise back office in Saudi Arabia and Egypt.
- Results moved from deep in the page to the third section, with large numbers on the only dark band.
- Stock photos, the dot map and floating notification cards are gone. No icons.
- Arabic type: no letter-spacing, generous line height, Latin names isolated with `<bdi>` so mixed lines read in order.
- Copy comes from the Arabic staging page, shortened in places. A few headings and labels are new.

## Check before sending

- The staging banner says its data is not real. Confirm the nine result figures, three testimonials, names and companies.
- The palette (dark petrol and green) is a proposal, not taken from a brand guide. The logo is set as text.
- The English page and the rendered live page were not reviewed.
