# Candidates, 3x analysis, 3x file review

Competition: u-bryanphan-the-cat-clearly-did-not-knock-over-that-f5637f22
"The Cat Clearly Did Not Knock Over That Mug", $2.02 top-10,
deadline 2026-12-25 21:45 WIB. Fee FREE verified before building:
API entryFeeUsd=null; kit `makefun fee show` -> HTTP 404 no_entry_fee
"it is free to enter". No fee paid.

WHY+SKILL: one-scene visual-comedy picture whose gag must read in
under 2 seconds, so ai-image-prompting
(~/workspace/skill-library/awesome-muse-skills/skills/ai-image-prompting/SKILL.md:
brief first, 5-layer prompt subject+context+style+composition+
technical, specificity over adjectives, negative constraints,
variations, iterate one variable) + illustrator
(skills/illustrator/SKILL.md: concept before rendering, 3-5 concept
thumbnails, focal point readable in <2s, documented style decisions,
limited palette). Both read fully, security-checked methodology-only,
no bundled scripts run. Free was only the entry filter, not the reason.

Brief: square 1024x1024, <=1 MiB PNG/JPEG at /output/entry.png; calm
house cat beside a freshly tipped coffee mug, spill visible, innocent
face; no text/watermark. Style decision: stylized 3D animated-film
render (non-realistic), warm cream/terracotta palette, one iconic
subject pair, generous negative space.

## Concepts compared (generated, visually QC'd by reading each image)
- A. Serene denial (CHOSEN, then iterated): chubby orange tabby,
  eyes closed, chin raised, paws neatly together, red mug tipped
  beside it, coffee spill + wet pawprint trail to its paws.
  On-subject yes; storytelling strongest (evidence vs denial);
  expression sells innocence; composition clean; craft high.
  Weakness: pawprints small -> one-variable iteration made the
  pawprint trail bolder/darker, everything else unchanged (A2, final).
- B. Wide-eyed grey cat staring at viewer, teal mug tipped right.
  Expression very strong, but mug/spill pushed to the right edge and
  partly cropped, ears folded oddly; storytelling weaker than A.
- C. Flat-vector black-and-white cat grooming a paw, side-eye,
  terracotta mug huge. Mug/spill clearest, but cat reads sly/guilty
  rather than innocent, tongue shape odd, empty top half.

## 3x analysis
1. Criteria/judge scoring: judge order is (1) on-subject innocent cat
   beside knocked-over mug, (2) instant storytelling, (3) expression/
   body language, (4) composition, (5) craft; polish alone does not
   count. A2 hits 1 exactly, adds a second storytelling beat
   (pawprint evidence) for 2, serene closed-eyes denial for 3,
   cat+mug taken in together for 4, clean stylized render for 5.
2. Winning pattern / differentiation: competitor content is withheld
   (blind rounds), so this is a simulation, UNVERIFIED. Simulated
   generic rivals: cute cat + mug with no extra beat, or guilty-face
   cat. A2 differentiates on the denial-vs-evidence contrast, which
   is the joke in the title, readable without any caption/text.
3. Build weaknesses: pawprints still a secondary detail at thumbnail
   size (mitigated by the bolding iteration; the core gag does not
   depend on them); mug is smaller than the cat (kept, so the
   expression stays the focal point); warm-on-warm palette could
   soften contrast (red mug + dark spill anchor the left side).

## 3x file review (before submit)
1. Compliance vs criteria/rules: main.py at repo root writes
   /output/entry.png; image is 1024x1024 JPEG, 173,184 bytes
   (<=1,048,576 gate); one cat, one tipped mug, spill, innocent face;
   no text/watermark/people/extra animals; new repo created after
   open; OSI MIT LICENSE; Force_Last, max 5/day, transcripts required.
2. Entry file contents: main.py run locally from a fresh clone writes
   /output/entry.png byte-identical to shipped entry.jpg; size guard
   fails closed outside the gate range; no network, no secrets, reads
   only the shipped image beside it.
3. Package: README carries the 3 make.fun badges (competition, rank,
   reward) for bento14/cat-mug-f5637f22, competition link, and a plain
   description; LICENSE is MIT; CANDIDATES.md (this file) records the
   concepts and 3x+3x.
