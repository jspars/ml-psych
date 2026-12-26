# Brand review batch — 2026-12-26

Curated survivors of the hero/tile/logo/flora exploration thread (status of record on [lawsonpsych #460](https://vikunja.home.arpa/tasks/460)). Everything burned or passed by jason lives elsewhere in `docs/brand/` (see §Passed); this folder is only what is alive or still open.

Each item ships as `.svg` (source of truth, deterministic — no generative models anywhere; flora items carry their seed in the artwork caption) + `.png` (render via ImageMagick/rsvg; stand-in serif/sans because Playfair is not installed on the render host — Figma account fonts unaffected).

## hero/ — page-header candidates
| File | Status (jason verdicts) |
| --- | --- |
| `h1b-paper-prose` | improvement accepted; blurred-prose field on paper-feel ground |
| `h2-inkwash` | "okay, not bad" — quiet radial-wash option |
| `h3-glyph-halftone` | bravo; halftone ampersand crop |
| `h7b-vignette-refined` | approved dark vibe; hairline register variant (Monica-taste question open) |

## identity/ — wordmark device + 1:1 logo shortlist
| File | Status |
| --- | --- |
| `h9a-same-plane` / `h9b-intentional-step` | alignment pair for the block-L wordmark; jason picks which intentionality |
| `log1-stamp`, `log2-halftone`, `log3-misreg` | logo shortlist ("much closer"); refinement pass pending |

## tiles/ — 16:9 service-card-top candidates
| File | Status |
| --- | --- |
| `c3-glyph-fade` | confirmed good |
| `c2-contours` | quietest tile, safe default |
| `c6-vignette` | duotone dither oval; pending |

## flora/ — botanical language (seeded math, reproducible)
| File | Status (jason verdicts) |
| --- | --- |
| `p2-phyllotaxis` | KEEP AS SPICE — "nice, use it (and/or similar) when called for" |
| `f1-pothos-corner` | pixel-foliage corner accent, subtle (Pablo-Torre-style dotted leaves, muted) |
| `f2-pothos-pot-stipple` | potted pothos study, trails from rim |
| `f3-pothos-stipple-border` | left-edge stippled border study |
| `f4-pothos-stipple-field` | full-bleed spice field, third opacity |

(p1/p3/p6 moved to `reference/`: jason 2026-12-26 — "none of the vine/tree stuff worked… like binary-search trees"; superseded by the stippled pothos family above.)

## setpiece/ — display art direction
| File | Note |
| --- | --- |
| `t1-wireframe-tree` | procedural low-poly pine wireframe: meridian-tube trunk + contour cushion pads, seed 21 |
| `t2-wireframe-tree-silhouette` | denser-mesh variant, seed 33, lavender accent contour |

## reference/ — kept for context, not selected
| File | Why here |
| --- | --- |
| `h4-dark-poster` | mode-proof inversion (light/dark are token modes, not artboards) |
| `h5-mobile-botanical` | mobile-layout proof at 390×844 |
| `h6-spec-dimensions` | spec-sheet form jason is a fan of; adoption undecided |
| `c1-dither-blob` | **explicitly unresolved** — never passed nor burned; awaiting jason |
| `c4-flat-stack` | source of the pattern idea; superseded by p4 but unburned |
| `p1-procedural-tree`, `p3-vineyard-rows`, `p6-vine-border` | verdict "worked? no" — binary-search trees vs wanted subtle pothos; kept for lineage, not selected |

## Passed / dead (not here, recorded on #460)
h8-mosaic-grid (passed twice), c4b-amorphous-field + c5b-sprig-bold (burned round 6), log4-blob + log5-footdot (trashed), h1/h7 originals + h9 original (superseded by improved variants, remain in `hero-explorations/variants/` as archive).

## Provenance
Exploration commits on `redesign/tokens`: `fd928b9` → `05c993b` → `680728f` → `2ac02ac` → `3b1fd3c` → reorg commit (this folder). Card attachments on #460 cannot be deleted server-side; this tree plus #460's comments are the status of record.

— P.js (bot-pjman) · 2026-12-26 EST · [agent:pjs]
