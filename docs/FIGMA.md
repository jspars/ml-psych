# Figma on ml-psych — binding working agreement

**Status:** binding (2026-12-04). This is not a tutorial. It is the rulebook the
PM agent files cards against and the Figma agent works inside. If a card
contradicts this document, the card is wrong and gets rewritten.

**Authority order.** Figma's own documentation is gospel:

- Server docs: <https://developers.figma.com/docs/figma-mcp-server/>
- Tools reference: <https://developers.figma.com/docs/figma-mcp-server/tools-and-prompts/>
- Write to canvas: <https://developers.figma.com/docs/figma-mcp-server/write-to-canvas/>
- Rate limits & access: <https://developers.figma.com/docs/figma-mcp-server/rate-limits-access/>
- Skills (served by the server): `skill://figma/figma-use/SKILL.md`,
  `skill://figma/figma-design-to-code/SKILL.md`,
  `skill://figma/figma-generate-design/SKILL.md`

Where this document and the official docs disagree, **the official docs win** and
this file is edited in the same working session. This file adds project policy;
it never overrides a Figma limitation.

Companions that are also binding: `docs/DESIGN.md` (design spec),
`src/styles/_tokens.scss` (token truth), `@skill:ml-psych`, `@skill:taskmaster`,
`@skill:phi-discipline`.

---

## 1. What Figma is for on this project

Figma is the **design-side source of truth for reusable visual units**: the
token mirror, the primitives (Card, Button, and whatever else earns a
component), and the section-level artwork that the Svelte build implements.

It is used for four things and nothing else:

1. **Primitive anatomy** — the slot/sizing/spacing model of a component, so
   `Card.svelte` and `Card/Light` cannot drift apart.
2. **Section composition** — how Hero, ServiceGrid, PageHeader, Faq, CTA are
   arranged, at both breakpoints.
3. **Token mirror** — Figma Variables imported from `docs/figma/*.json`, so a
   designer sees the same palette and type scale the code uses.
4. **Visual review surface** — a place jason can look at a section without
   running the build.

### Out of scope — do not use Figma for these

- **Content authoring.** Copy lives in `src/lib/data/`. Figma text layers are
  placeholders; a Figma-approved string is never automatically production copy
  (the Card bodies are the cautionary example — two of three are agent drafts).
- **Being a second sitemap.** `ROUTES` in `src/lib/site.js` is the sitemap.
  A Figma page named `/resources` does not create a route.
- **Any patient/member data, screenshots of portals, or clinical flows.** PHI
  never enters Figma. `@skill:phi-discipline` applies to Figma text layers and
  to every card that touches them.
- **Image generation.** `generate_image` and `generate_vector_illustration`
  spend AI credits and produce unbranded art. Brand imagery is jason's call and
  arrives as an approved asset, not a prompt.
- **Net-new fonts, colours, or icon sets.** The palette and faces are settled
  (see §3, §4). "It looked better" is not a reason.
- **Figma Make, code layers, shaders, generative plugins, Weave.** Wrong tool
  for a static marketing site; all are denied in §8.

---

## 2. Files — one design file, no per-task sprawl

| File                  | Purpose                              | fileKey                          |
| :-------------------- | :----------------------------------- | :------------------------------- |
| `Primitives`          | token mirror + Card/Button sheets    | **`eoBEQJIflblnY91pRKMn7k`**     |
| `ml-psych (sections)` | section frames, one page per section | _record from URL once it exists_ |

Node map for `Primitives` (verified 2026-12-04; additions 2026-12-26): page `0:1` ·
Button sheet `2:2` (`section/light` `2:5`, `section/dark` `2:6`) · Card sheet `11:2`
(`section/light` `11:5`, `section/dark` `11:6`) · variable collection "Colors, Space,
Radius, Layout" `30:2` (modes Light `30:0`, Dark `30:1`) · page `Containers` `41:2` ·
page `Content Elements` `45:36` · page `Practice Elements` `49:6`.

### Current state of `Primitives` (measured 2026-12-04 — do not assume better)

> **Update 2026-12-26:** the bullets below are history where noted. The colors/space/
radius/layout collection is imported (`30:2`, Light+Dark — [lawsonpsych
> #29](https://vikunja.home.arpa/tasks/452)); the Button+Card sheets are bound to it
> ([#31](https://vikunja.home.arpa/tasks/454), in Review); kit pages Containers /
> Content Elements / Practice Elements exist ([#32](https://vikunja.home.arpa/tasks/455),
> [#33](https://vikunja.home.arpa/tasks/456),
> [#36](https://vikunja.home.arpa/tasks/459), in Review). The typography collection is
> still outstanding ([#30](https://vikunja.home.arpa/tasks/453)) — type-scale steps
> cannot mode-bind until it lands.

Read directly off the file with `use_figma`:

- **Zero component sets.** Button is **30 loose frames** inside the two section
  frames (0 components, 32 frames total); Card is **two standalone components**
  named `Component 1` / `Component 2` (14 frames, 2 components). So the
  "Variant=…, State=…, Theme=…" names are _frame names_, not variant
  properties, and **no `Content` variant property exists** — a task that says
  "confirm the Content variant" is describing something that was never built.
- **Zero variable collections.** `getLocalVariableCollectionsAsync()` returns
  `[]`. The `docs/figma/*.json` tokens and typography were **never imported**
  into this file, so nothing on either sheet can be variable-bound yet.
- **Unbound fills, and at least one stale colour.** Sampled Card text fills are
  raw, not bound; one is `#12283D`, the _superseded_ indigo that
  `_tokens.scss` replaced with `--ink-deep #26243A`.

Consequence: **L0 is not done.** Importing the token/typography collections is a
prerequisite for any L1 card that claims "variables bound", and it comes before
the renames and restrokes in [lawsonpsych #15](https://vikunja.home.arpa/tasks/282).

Rules:

- **The account is `jason@jspars.com`.** Two teams are named _jsDesign_:
  `team::1691604363165728958` (Professional, Full seat — the one to use) and
  `team::1691728043533515997` (starter, View seat). Authorising the MCP through
  the wrong team, or the wrong _account_, produces a healthy-looking connection
  with none of the files — always `whoami` first.
- **One file per purpose, a page per unit.** Never `create_new_file` for a task;
  it lands in drafts and fragments the source of truth. New files are jason's
  hands only.
- **Every card carries its `fileKey` and `nodeId`.** The remote server cannot
  see your Figma selection — a link in the prompt is the only targeting
  mechanism, so it belongs in the card, not in chat.
- fileKey comes from the URL: `figma.com/design/:fileKey/:name?node-id=1-2`
  → fileKey `:fileKey`, nodeId `1:2` (hyphens become colons).
- **Duplicate before a risky pass.** There is no undo API. A bulk rename or a
  30-variant restroke is done on a duplicate page, verified, then applied.

---

## 3. Tokens — code is the truth, Figma mirrors it

`src/styles/_tokens.scss` is the source. `docs/figma/*.json` (DTCG) is the
export, and Figma Variables are the mirror. Direction of flow is one-way:
**code → JSON → Figma.** A variable invented in Figma does not become a token.

- Two collections, exactly as `docs/figma/README.md` describes:
  - **Colour/space/radius/layout** — modes `Light` / `Dark`, imported from
    `tokens.light.json` then `tokens.dark.json`.
  - **Typography** — modes `Desktop` / `Mobile`, from `typography.*.json`.
    Separate collection on purpose: its modes mean viewport, not theme.
- **`Import mode` patches, it never creates.** Duplicate the mode first; that
  step is mandatory, not stylistic.
- **Layers bind variables, never raw hex.** A fill typed as `#B5B49A` is a bug,
  same as `var(--sage)` in a component is a bug. Both are the palette leaking
  past the semantic layer.
- **Semantic over raw, on both sides.** Components and layers reference
  `surface-raised`, `text-muted`, `border` — not `paper`, `sage-deep`, `sage`.
  If a semantic token is missing, add the alias in `_tokens.scss` first, then
  re-export, then import. Never invent the alias in Figma.
- `--sage` and `--lavender` are **decorative only**, never text. Anything
  legible uses the `-deep` variant. This is an AA gate, not a preference.

---

## 4. Palette and typography — do not improvise

Raw palette (the whole of it): `ink #3A3961`, `ink-deep #26243A`,
`sage #B5B49A`, `sage-deep #65644E`, `cream #E5E3DE`, `paper #F2F1EC`,
`lavender #8B7FB8`, `lavender-deep #5F5488`, plus `border-strong #7C7A72`.

Faces (revised Dec 2026 — typography flip, DESIGN.md §8): **Playfair Display**
(display, 600/700), **Source Serif 4** (prose voice, 400/500/600) and **Source Sans 3**
(interface chrome only — nav, buttons, eyebrows, footer meta; 400/500/600). Inter is
retired from the stack. The Brittany signature is an **image asset**, never a font.

> The two new faces must be uploaded to the Figma account before any text layer can
> set them (§4 rule below) — that upload is jason's hands; until it happens every
> `loadFontAsync` for Source Serif 4 / Source Sans 3 fails.

- **Fonts must be uploaded to the Figma account**, not merely installed on the
  Mac. A font that exists only locally is unavailable to the MCP server and
  every text write fails. If `loadFontAsync` cannot resolve a face, the fix is
  in Figma's account settings, not in the code.
- The type scale is the six `--step-*` clamps. A designer does not add a
  "step-2.5"; a new step is a token change with a DESIGN.md edit.
- Light and dark are token modes, not separate artboards. There is no `theme`
  prop anywhere.

---

## 5. The build ladder — how work is sized

This is the rule that makes cards writable by an agent and reviewable by a
human. Every visual unit on this project sits on exactly one rung.

| Level  | Name               | Examples                                | Lives in                             | Figma                         |
| :----- | :----------------- | :-------------------------------------- | :----------------------------------- | :---------------------------- |
| **L0** | Token              | `surface-raised`, `step-3`              | `_tokens.scss` → `docs/figma/*.json` | Variables                     |
| **L1** | Primitive / atom   | Button, Card, Icon                      | `src/lib/components/primitives/`     | component set, own page       |
| **L2** | Compound primitive | Container, Section, Prose               | `src/lib/components/primitives/`     | frame with slots              |
| **L3** | Section            | Hero, ServiceGrid, PageHeader, Faq, CTA | `src/lib/components/sections/`       | one frame per breakpoint      |
| **L4** | Page / route       | `/faq`, `/fees_and_insurance`           | `src/routes/<route>/`                | assembled frame, by reference |
| **L5** | Flow               | intake → contact → HushMail             | nowhere in Figma Design              | FigJam, research only         |

**The composition rule.** A level-N artifact may only be built from
level-(N−1) parts. A section is assembled from primitives, never from raw
rectangles. A page is assembled from section _instances_, never redrawn. If a
section needs a part that does not exist yet, that part becomes its own L1/L2
card and the section card is `blocked: task:<that card>`.

**The chunk test.** A work chunk is correctly sized when a reviewer can accept
or reject it **without looking at any other unreviewed work**. Small chunks
compose: token → primitive → section → page. Small pieces are assembled into
bigger pieces; bigger pieces are assembled into sections; sections make pages.
Nobody builds a page in one pass, and nobody ships a "small" chunk that only
makes sense once three other chunks land.

**One card = one rung = one artifact.** Card types that are allowed:

- one L1 primitive (both sides: Figma anatomy + Svelte component)
- one L2 compound primitive
- one L3 section (per breakpoint pair; light+dark are modes, not extra cards)
- one mechanical hygiene pass that touches one rung only (e.g. "restroke the
  Button variants", "rename the Card sets") — these are _passes_, not ladders,
  and they still name their rung
- one L4 page assembly, only after every section it needs is `done`

Forbidden: "build the homepage", "restyle the site", "match Figma to code" with
no node, "fix the design system".

---

## 6. Cards — taskmaster rules, applied here

Every card follows `@skill:taskmaster` exactly. Non-negotiables on this board
(`lawsonpsych.com`, project 16, view 70):

- **Contract block, fenced, at the top**, five fields, filled at create:
  `next` / `owner` / `blocked` / `area` / `done-when`. No `unknown`, no
  "TBD". A field you cannot fill means the card is not ready to file.
- `area:` matches the card's area label — `website` for design+code work that
  ships on the site, `practice-ops` only when it is admin tooling.
- Labels: `type:design` for Figma-side work, `layer:frontend` when Svelte lands
  in the same card, `who:jason` when his hands are required.
- **Lane is derived.** `blocked: none` → Unassigned/Assigned; any real blocker →
  Long-horizon; complete → Review (`eab308`); accepted → Done (`15803d`).
- **Claim identity = assignee.** Unassigned cards have no assignee. Whoever
  takes the card assigns themselves and moves it to In progress.
  The Figma agent is the bot user **Figma.js** (`bot-figma`, user 8); the PM is
  **P.js** (`bot-pjman`, user 7). Verified 2026-12-04 on project 16: Figma.js
  can read the project/buckets/view/tasks/labels/comments and can create and
  update tasks, comment, assign itself and move buckets. Two things were needed
  and both bit once — **the bot must be a member of the project**, not merely
  scoped, and the token must be the live one (a revoked token answers `401`
  where an unshared project answers `403`).
- **WIP ≤ 2** for the Figma agent, same as hermes.
- **Evidence goes in the card comment**, not chat: node links, `get_screenshot`
  output, build output, what was verified vs assumed.
- **PHI gate** before any comment, card or Figma text write.

### Required card shape for Figma work

````md
```
next:       <imperative physical action — "rename the two Card component sets">
owner:      agent
blocked:    none
area:       website
done-when:  <verifiable by a stranger, e.g. "Primitives file shows Card/Light and
            Card/Dark sets; get_metadata on page 1 lists both names">
```

**Level:** L1 (Card) · **File:** `Primitives` · fileKey `…` · node `2:2`
**Breakpoints:** desktop + mobile · **Modes:** light + dark
**Out of scope for this card:** <what a reader would otherwise assume>

Acceptance:

- [ ] anatomy matches DESIGN.md §4.2 slot model
- [ ] variables bound, zero raw hex
- [ ] screenshot attached to the card
- [ ] code side: `Card.svelte` unchanged / updated (say which)
````

A card without fileKey, node, level and acceptance criteria is not workable and
goes back to Assigned.

---

## 7. Operating the MCP server (gospel-aligned)

- **Session first.** Once the fileKey is known, `create_session(fileKey,
description)` before any file tool — for read-only work too. Pass the returned
  `sessionId` unchanged on every later call, including across files.
- **Skill before tool.** `use_figma` requires the `figma-use` skill loaded
  first; `get_design_context` requires `figma-design-to-code`;
  `generate_diagram` requires `figma-generate-diagram`. Load them from
  `skill://figma/<name>/SKILL.md` via `read_mcp_resource` and pass
  `skillNames: "resource:<name>"` so the call is logged honestly.
- **Link in every prompt.** The remote server cannot read your Figma selection.
  Every read prompt carries a file or selection URL.
- **Read the outline before the design.** `get_metadata` first (lightweight XML,
  cheap), then `get_design_context` on the one node you actually need. Do not
  select a whole page and ask for everything.
- **Write in small steps.** Variables → components → layout, checking between
  steps. This is the same chunking as §5 and it is also Figma's own advice.
- **`use_figma` cannot add images.** Images arrive via `upload_assets`
  (`download_assets` first to move them between files).
- **48,000 UTF-8 bytes per call.** If a read is too big, narrow the node.
- **Rate limits** (`rate-limits-access`): read tools are quota'd, write tools
  (`use_figma`, `create_new_file`, `add_code_connect_map`, `whoami`) are not.
  Our account is **Professional, Full seat** (`jason@jspars.com`, team
  `team::1691604363165728958`, plan _jsDesign_) → **200 read calls/day, 10/min**.
  A View seat on the second team (`team::1691728043533515997`, starter) carries
  only 20/month, so **do not authorise the agent through that team**. Budget a
  section pass at roughly 10–20 calls: metadata, a few design contexts, a
  screenshot, the write, then a verify.
- **Capability probe, 2026-12-04** (on the wrong account, kept only as a
  record): `create_new_file` → ok; `create_session` + `get_metadata` → ok;
  `use_figma` write (frame + text) → ok. Re-verified on the correct account once
  the first real fileKey lands; until then treat write access as proven but
  untested on `jsDesign`.
- **Connection record, 2026-12-26.** The connected runtime is **opencode on
  jserver** (v2.6.7, `~/.local/bin/opencode`; server entry `figma` in
  `~/.config/opencode/opencode.jsonc`). Auth: `opencode mcp auth figma` —
  Figma's OAuth with opencode's catalog client id; the callback listener binds
  jserver loopback on a per-run port, so the operator bridges it with
  `ssh -N -L <port>:127.0.0.1:<port> -p 9922 js@jserver` and lets the browser
  redirect ride the tunnel — the proven path, 2026-12-26. Auth codes are
  single-use and die in about a minute, so never relay a copied callback URL
  (two such relays expired in flight); the TUI's paste-the-redirect-URL prompt
  exists for the same window and is only useful inside it. Verified after
  connecting: `whoami` → `jason@jspars.com`, jsDesign **Full** seat
  `team::1691604363165728958`; `create_session` + `get_metadata` on the
  `Primitives` fileKey → ok, no permission errors.
- **Cost rule, 2026-12-26 (jason): bite-size only, no open-ended agent loops.**
  The MCP calls themselves are free (quota-capped reads); the ~$20–30 a prior
  Figma run burned was hosted-model agent-loop spend around them. So: one card
  = one bite with an enumerated call plan posted as a comment before executing;
  reads per bite stay inside the §7 10–20 call budget; execution goes through
  the zero-LLM driver **`~/.local/bin/figma-mcp`** (speaks MCP streamable-HTTP
  straight to `https://mcp.figma.com/mcp` with the OAuth bearer opencode stored
  in its credential db, refreshes on 401, never prints tokens; `figma-mcp
tools|call|whoami`). If an LLM loop is ever unavoidable, pin the cheapest
  enabled model and stop at the card's done-when.
- **Pi is NOT a viable native client, do not retry sign-in.** Figma's dynamic
  client registration (`api.figma.com/v1/oauth/mcp/register`) answers **403**
  to any client outside their MCP catalog (probed 2026-12-26); their docs gate
  new clients behind a waitlist form. A Pi MCP server pointed at
  `https://mcp.figma.com/mcp` therefore parks in `signIn` forever. The
  waitlist is not being pursued (jason, 2026-12-26). Read-only stopgap while
  this stands: Figma REST API + a personal access token at
  `~/.secrets/figma-pat` (0600) — file/node reads and rendered images, no
  canvas writes.

---

## 8. Tool allow / deny

| Tool                                                           | Policy                                                                                         |
| :------------------------------------------------------------- | :--------------------------------------------------------------------------------------------- |
| `get_metadata`, `get_screenshot`, `get_design_context`         | **allowed** — the normal read path                                                             |
| `get_variable_defs`, `get_libraries`, `search_design_system`   | **allowed** — use before creating anything                                                     |
| `get_comments`, `get_figjam`                                   | allowed (comments are review input)                                                            |
| `use_figma`                                                    | **allowed with the `figma-use` skill loaded**                                                  |
| `upload_assets`, `download_assets`                             | allowed — approved assets only                                                                 |
| `create_new_file`                                              | **denied** unless the card says so and jason approved                                          |
| `create_branch`                                                | denied (Organization/Enterprise only; not our plan)                                            |
| `generate_image`, `generate_vector_illustration`               | **denied** — credits + brand                                                                   |
| `generate_figma_design`, `html_to_figma`, `send_code_to_figma` | **denied** — produces flat layers that bypass the design system; the Svelte build is the truth |
| shaders, generative plugins, `send_figma_design`/Weave/Make    | **denied** — out of scope (§1)                                                                 |
| `get_code_connect_*`, `add_code_connect_map`                   | deferred until a component set is stable and published                                         |
| the old Talk-to-Figma bridge (`talk-to-figma__*`)              | **retired** — see §11                                                                          |

---

## 9. Figma ↔ code contract

A unit is **done** only when both sides exist and agree:

- Figma: the component/frame with variables bound, light+dark modes, mobile+
  desktop, named per `Primitives / Card` convention.
- Code: the Svelte component with semantic tokens only, new file (v2 components
  are brand-new files — never edit v1: `Navbar.svelte`, root `PageHeader.svelte`,
  `NewHero`/`OldHero`, `CardGroup`).
- Agreement: anatomy names match props; spacing comes from the token scale, not
  from matching pixels by eye.

Hard limits that survive any Figma change:

- **`/privacy` copy is frozen** — restyle only, byte-identical.
- Never commit to `prod`; v2 work lands on `redesign/tokens`.
- No `svelte-check`. Verify with `npm run build` (+ `npm run lint`).
- No third-party runtime requests. The HushMail embed on contact is the one
  sanctioned exception.

---

## 10. PM review checklist

Before a Figma card leaves Review:

1. `fileKey` and node in the card resolve to the thing described.
2. The rung is right — an L1 card did not smuggle in a section, a section card
   did not redraw primitives.
3. Zero raw hex in the touched layers; variables bound; both modes shown.
4. Fonts resolved (no fallback face in the screenshot).
5. Evidence present: screenshot + the tool output that proves the change
   (`get_metadata` listing the renamed sets, `get_variable_defs` showing bindings).
6. Code side either updated in the same card or explicitly out of scope.
7. Nothing touched that the card did not name; nothing named that the card
   skipped without a comment.

---

## 11. Traps and stale assumptions

- **The old bridge is superseded.** `docs/REDESIGN-CONTEXT.md` §5–§6 describes
  the Talk-to-Figma MCP bridge and its limitation list (no `figma.variables.*`,
  no variant-set creation, no `set_stroke_align`, fragile channels). The
  official remote server does all of it. **Read §5–§6 as history, not
  instruction.** Task 282's "Figma-UI hands only" framing came from those
  limits and should be re-scoped against this server.
- **No undo API.** Bulk edits are applied to a duplicate first.
- **`whoami` is the identity check** when a tool 403s: wrong Figma account is
  the usual cause, not a broken file.
- **A missing font is an account problem**, not a code problem (§4).
- **Starter-plan quota is paper-thin.** Published table: no read quota on
  Starter. Empirically fine on 2026-12-04. If the first probe of a session
  fails with a plan error, escalate instead of retrying.
- **Figma ≠ content.** A polished frame with placeholder copy is finished
  design work and unfinished _page_ work. Do not close a page card on a frame
  alone.
- **The MCP server has no delete tool.** Probe files, duplicates and test
  frames accumulate — name them `… (safe to delete)` and tell jason.

---

## 12. Who owns what

| Act                                                        | Owner                                  |
| :--------------------------------------------------------- | :------------------------------------- |
| File structure, page naming, publishing libraries, renames | jason                                  |
| New files, deleting files, plan/seat decisions             | jason                                  |
| Cards, sizing against §5, curation, review, Done           | PM agent                               |
| Figma reads/writes inside a card's scope                   | Figma agent (opencode on jserver)      |
| Svelte implementation of a section                         | hermes, unless the card says otherwise |
| Copy and clinical wording                                  | Monica / jason (`owner: jason` cards)  |
| PHI gate                                                   | every agent, every write               |

**Why a separate agent.** hermes runs on the Hermes APP harness; the Figma
agent runs in **opencode — on jserver since 2026-12-26** (the Mac lost sshd and
is unreachable; jserver is where the agents live, and opencode is the runtime
Figma's catalog admits). One project, two runtimes, one board. Cards are the
only handoff channel; do not carry scope in chat.

---

## 13. Open items

1. **Import the token collections into `Primitives`** (L0) — half done. The
   colors/space/radius/layout collection landed 2026-12-26 (`30:2`, Light+Dark;
   [lawsonpsych #29](https://vikunja.home.arpa/tasks/452), accepted by jason). The
   **typography collection is still outstanding** ([#30](https://vikunja.home.arpa/tasks/453)): `typography.desktop/mobile`
   have never been imported, so `type/size/*` steps cannot mode-bind yet. Same
   procedure per `docs/figma/README.md`: duplicate the mode _first_, then
   `Import mode`. The exports carry the flipped type stack (`font.family.display`
   = Playfair Display, `font.family.body` = Source Serif 4, `font.family.ui` =
   Source Sans 3) — import the current JSON, not an older copy.
2. **Sections file** — record its `fileKey` when it exists. `Primitives` is
   recorded (§2); the MCP grant cannot list files (REST `/v1/me` → 403 "Invalid
   scope") and the desktop browser is not signed into Figma, so a pasted URL is
   the only route in.
3. Re-scope [lawsonpsych #15](https://vikunja.home.arpa/tasks/282): the Card
   renames are `use_figma` work, the Button "component set" does not exist (30
   loose frames), and the Content variant property it asks to confirm was never
   built. Its stroke-inside pass is real and measurable (`5:10`, `5:11`, `5:14`
   are 103×46 against the 100×43 target).
4. Publish `Primitives` as a library on the Professional team
   (`team::1691604363165728958`) — needed before `search_design_system` or Code
   Connect is worth anything.
5. Tidy `~/.secrets/opencode_mcp_keys`: the Figma.js token appears on lines 3–10
   (eight identical copies) alongside the revoked one on line 2. Keep one line,
   delete the rest, and remove the revoked value.
