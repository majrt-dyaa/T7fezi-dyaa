---
name: majarra-diya
description: Rules for working on «مجرّة ضياء» (Diya Galaxy), the term-long motivational competition site for a Quran halaqa. Use before any change to term.html, its design, scoring, Firebase rules or data in the majrt-dyaa/t7fezi-dyaa repo.
---

# مجرّة ضياء: rules for working on the site

## What the site is
A term-long motivational competition for middle-school boys in a Quran halaqa («فريق ضياء»).
- **Shuttles (مكوكات):** groups of students. They race by **average** points per member, shown as distance (كم).
- **Students:** earn ranks, badges and a streak (🔥). Supervisors record scores weekly, and the manager releases weeks.
- **Live site:** https://majrt-dyaa.github.io/T7fezi-dyaa/term.html (repo `majrt-dyaa/t7fezi-dyaa`, Firebase project `t7fezi-dyaa`).

## Hard rules (never break without the owner's explicit approval)
1. **No music or sound effects, ever.** These are Quran students.
2. **Keep the scoring system as is:** item values, averages, ranks and badges. Don't change it, and don't remove or shorten any feature.
3. **Keep the data compatible:** the Firestore document names and fields, and student data.
4. **Firestore rejects nested arrays.** Store `[[v,l]]` as `[{v,l}]`.
5. **Never shame a struggling student:** no negative labels and no public low scores. Don't judge intentions or sincerity.
6. **Arabic first, RTL everywhere, mobile first.**

## Identity: «سماء الصحراء» (desert sky)
- **Colors:** night navy `#0B1129`, surfaces `#182046`/`#202A55`, ink `#F3EEDF`, teal `#5FB9B2`, sand `#E9C08A`, gold `#F2C46D`, coral `#E58A63`.
- **Fonts:** headings in **Thmanyah Serif Display** (`thmanyahserifdisplay`, 700). Body in **Thmanyah Sans** (`thmanyahsans`, 400 and 700). Embedded unmodified. The license forbids subsetting, converting, or adding the raw font files to the repo. Glyphs it lacks (٫ ٬ ↑ ↓) come from `Marks` (IBM Plex, OFL).
- **Surfaces:** solid, calm, little glow, little motion. No glassmorphism, no gradient text.
- **Logo:** the Diya logo image is the identity, and it also sits on the rocket.
- **Station names:** Arabic star names, from الكثيب to درب التبانة.
- **Celebrations:** calm four-point stars in identity colors, never confetti.
- Auctions are hidden behind a toggle (`meta.auc`). Leave them off unless asked.

## Code map (single file `term.html`)
- **Data layer:**
  - `Store` is Firebase compat 10.12.2, or `demoStore` (localStorage) when `?demo`.
  - `S.raw` holds the `term/*` docs: `meta`, `groups`, `students`, `wall`, `bonus`, `duels`, `hall`, `auctions`.
  - `wN` holds week N scores keyed by student id.
  - `bwN` holds the archived benefits of week N.
- **Benefits:** `S.ben` = archive (`bwN`) + live `term_ben` after `meta.benCut`. Change them only via `benPatch`/`benDel`.
- **Security:**
  - Students read week docs only once released. A per-doc subscription is enforced by the Firestore rules.
  - Supervisors write only their students (`term_scope/{uid}`). The admin client syncs `term_scope` and `term_gm` automatically.
- **Transfers:** `s.h=[{g,to}]` keeps past weeks with the old shuttle. Use `gAt`, `membersAt` and `gPts`.
- **Rank thresholds:** fixed by `meta.rkMax` (use `RKMAX()`, not `termMax()`).
- **Ties:** `studentsRanked()` gives a shared `rk`. Use `rkOf(L,sid)`.
- **Rendering:** template strings plus `RENDER()`, and `emit()` clears the caches.
- **Graphics:** the `GFX` module is pure WebGL (galaxy background, 3D space map, weekly reveal). Quality is `localStorage['majrah-gfx-q']` (0/1/2), with a fallback when WebGL is missing.

## How to work
- Work on a **branch** and open a **pull request**. Never push straight to `main`.
- One AI per task. Don't edit `term.html` in parallel with another agent, because it is one file.
- Don't touch the base64 font/logo blocks.
- Changes to Firestore rules go in a separate file. The owner publishes them in the Firebase console.
- **Before you finish:**
  - Open the page with `?demo` at 390px and 1440px wide and check the console for errors.
  - Click through السباق, لوحة الشرف, الجدارية, رحلتي and الإدارة.
  - Say plainly what you could not test.
- Write the PR description in Arabic. List what changed, what was tested, and anything the owner must do (rules, settings).
