# Duel record — ANCHOR-7 (revision 1)

Gate: pairwise duel, both orders, against a strong complete mock
(997 chars, LOCKED BIBLE / Milo) covering all six brief areas.
Candidate: 1,000 chars exactly.

Judge sim note: the competition judge is z-ai/glm-5.3-flash
(superbot, reasoning high). The real model was not reachable for
free in this run: Dahl GLM-5.3-Flash returned HTTP 402 (no allocated
tokens), OpenRouter free models returned HTTP 429 (daily free quota
exhausted), and the DeepSeek free route returned HTTP 403. The duel
therefore used an internal judge with the published judge criteria,
blind to entry identity, once in each order. This is an imperfection
of the sim, not a GLM result.

Results:
- Order AB (candidate first): candidate WIN, margin 3 — exact
  palette, seed/reference/LoRA weights, timed dialogue, mix levels,
  drift threshold and export specs; mock leaves more to guess.
- Order BA (mock first): candidate WIN, margin 4 — named anchors,
  exact seed/weights, timing, dB/LUFS levels, reject threshold and
  export specs; mock leaves key settings vague.

Dedup: checked 1,916 public entry titles; ANCHOR-7 in 0, Tala in 0,
teal streak in 0, raincoat in 0 (anchor alone in 128 generic titles).
Screening: first line names the system and the rejection rule.
