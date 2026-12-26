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
| `h9a-same-plane` | SELECTED direction — "same plane is better" |
| `log1-stamp` | keeper finalist |
| `log2-halftone` | keeper, **leader in the clubhouse** |
| `log3-misreg` | keeper, close second |

(h9b-intentional-step: "looks silly/broken af" → moved to `reference/`.)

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
| `p3-vineyard-rows` | backdrop-only per jason ("only one close to usable… already obfuscated a bit"); needs an obfuscation pass before any use |
| `p4-geometric-abstract` | "not terrible"; caveat noted — swatches read palette-demo-ish |
| `f1-pothos-corner` | **YES** — keep paired with its hi-res sibling |
| `f1b-pothos-corner-hires` | second variant: finer stipple cell (4.5) + vertical fade mask |
| `f3-pothos-stipple-border` | "not bad, too noisy" → superseded by f3b |
| `f3b-pothos-border-faded` | iteration II: finer stipple, per-cluster alpha jitter, white-fade mask, lower opacity |
| `f4-pothos-stipple-field` | "good good" — kept |

(`p1-procedural-tree` and `p6-vine-border`: burned/deleted this round — "too procedural" / explicit burn. `f2-pothos-pot-stipple`: "nah" → moved to `reference/`.)

## artifacts/ — composable detail pieces, same wiremesh grammar
| File | Status |
| --- | --- |
| `a1-wire-hanging-vines` | hanging vine strands: segmented droops + facet-fan leaves, seed 201 |
| `a2-wire-pod-mobile` | weave-ring prisms on an angular rail + end fans, seed 212 |
| `a3-wire-corner-trail` | angular bracket + two drooping wire vines, shown against placeholder type, seed 223 |

(first cut used organic outline-heart leaves; rebuilt to med-low-poly wiremesh grammar per jason.)

## setpiece/ — display art direction
| File | Status |
| --- | --- |
| `t3-wiremesh-shards` | med-low-poly sliver-fan canopy, faceted tube trunk, seed 51 (replaces the burned 90s-CAD t1) |
| `t4-wiremesh-dense` | denser web + root flare variant, seed 64 (replaces t2) |
| `t5-wiremesh-full-facets` | full facet-crown tree (jason ref 2 DNA): recursive limbs, continuous fan-mesh canopy, stretched edge silhouette, seed 77 |
| `t6-wiremesh-dense-bonsai` | dense-mesh bonsai (jason ref 1 DNA): two-layer fan canopy, weave trunk, root rungs, hanging pods, seed 88 |

(t1/t2 removed: "too 90s computer-graphic/CAD".)

## reference/ — kept for context, not selected
| File | Why here |
| --- | --- |
| `h4-dark-poster` | mode-proof inversion (light/dark are token modes, not artboards) |
| `h5-mobile-botanical` | mobile-layout proof at 390×844 |
| `h6-spec-dimensions` | spec-sheet form jason is a fan of; adoption undecided |
| `c1-dither-blob` | **explicitly unresolved** — never passed nor burned; awaiting jason |
| `c4-flat-stack` | source of the pattern idea; superseded by p4 but unburned |
| `f2-pothos-pot-stipple` | jason: "nah" → reference |
| `h9b-intentional-step` | "looks silly/broken af" → reference; h9a same-plane selected instead |

## Passed / dead (not here, recorded on #460)
h8-mosaic-grid (passed twice), c4b-amorphous-field + c5b-sprig-bold (burned round 6), log4-blob + log5-footdot (trashed), p1-procedural-tree + p6-vine-border (burned round 8: "too procedural" / explicit burn), t1/t2 wireframes (removed round 8: "too 90s CAD"), h9b (round 8), f2 (round 8), h1/h7 originals + h9 original (superseded, remain archived in `hero-explorations/variants/`).

## Provenance
Exploration commits on `redesign/tokens`: `fd928b9` → `05c993b` → `680728f` → `2ac02ac` → `3b1fd3c` → reorg commit (this folder). Card attachments on #460 cannot be deleted server-side; this tree plus #460's comments are the status of record.

— P.js (bot-pjman) · 2026-12-26 EST · [agent:pjs]
