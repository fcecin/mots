---
name: mots
description: >-
  Iterative Mirror-of-the-Self (Christopher Alexander) image generation workflow for
  Google Antigravity and Gemini subscriptions (tested with Nano Banana 3). Splits
  generation ("the Carpet Factory") from selection (a fresh, cold, blind judge subagent)
  across discard-and-reweave pairwise A/B rounds. Use when the user asks for Mirror of
  the Self / MotS image generation, or wants deeply human, unstaged images evolved
  through blind A/B judgment rather than image editing.
---

# Mirror of the Self (`mots`) Image Generation

Generate high-wholeness, unstaged images by iterating Christopher Alexander's
**Mirror-of-the-Self test** across blind pairwise **A vs. B** rounds.

You play **the Carpet Factory (Weaver)**. A separate, newly spawned read-only
subagent (`mots-judge`) plays **the Cold Chooser** on every single round.

## Non-Negotiable Rules

1. **Split the Weaver from the Chooser.** Never judge your own candidates in the
   same context that wrote their prompts. Define `mots-judge` once with
   `EnableWriteTools: false`, `EnableMCPTools: false`, and
   `EnableSubagentTools: false`, using the exact system prompt in
   [references/judge-prompt.md](./references/judge-prompt.md). Spawn a **brand-new**
   `mots-judge` conversation every round so it walks into the room completely cold.
2. **Never edit—discard and reweave from scratch.** Keep the round winner
   untouched. Discard the loser completely. Always generate the replacement
   challenger by invoking a **fresh `image-generator` subagent** (never reuse an
   earlier `image-generator` conversation to edit a previous image). Editing
   anchors lighting, framing, and synthetic flaws; discarding and reweaving
   lets the whole composition evolve freely.
3. **Strict visual blinding.** Never pass raw `image-generator` filenames (which
   leak prompt words, timestamps, and version numbers like `_v3` or `_relight`)
   to `mots-judge`. Always copy the two images into neutral scratch paths using
   [scripts/blind_pair.py](./scripts/blind_pair.py) with randomized or
   alternating slot order (`r<N>_img1.<ext>` vs. `r<N>_img2.<ext>`).
4. **No Ben Garrison literalism, no altar staging.** Accumulate concrete visual
   lessons from each round's diagnosis—see
   [references/carpet-factory.md](./references/carpet-factory.md) for weaving
   principles and common AI-slop traps to strip out.

## Procedure

### 1. Define the Cold Judge Once

Read [references/judge-prompt.md](./references/judge-prompt.md) and call
`define_subagent` with:
- `Name`: `"mots-judge"`
- `EnableWriteTools`: `false`
- `EnableMCPTools`: `false`
- `EnableSubagentTools`: `false`
- `SystemPrompt`: the prompt from `references/judge-prompt.md`.

### 2. Weave the Initial Pair (Round 1: A vs. B)

Unless the user already gave two starting candidates, launch **two fresh,
independent `image-generator` subagents in parallel** exploring two genuinely
distinct hypotheses for the user's intent (e.g. different framing, lighting,
camera distance, or human presence—not tiny wording tweaks of the same shot).

### 3. Run the Blind Pairwise Loop (Default: 4–5 Rounds)

Use the user's requested round count if specified; otherwise run **4 to 5
rounds** (Round 1 on the initial pair, then 3–4 fresh challengers).

For each round `N`:

1. **Blind the pair** into neutral filenames inside the conversation's `scratch/`
   directory:
   ```bash
   python3 <skill_dir>/scripts/blind_pair.py \
     --round <N> \
     --out-dir <conversation_artifact_dir>/scratch \
     --incumbent <winner_path> \
     --challenger <challenger_path>
   ```
   The script writes `r<N>_img1.<ext>` and `r<N>_img2.<ext>` in randomized slot
   order and prints a JSON mapping (`slot_to_role`, `slot_to_source`) for your
   private bookkeeping only. Never share that mapping with the judge.
2. **Invoke a brand-new `mots-judge` subagent**, passing ONLY:
   - the two blinded paths (`Image 1` and `Image 2`), and
   - the user's original creative intent or quote (never your prompt notes,
     never which image is older or newer).
3. **Decode the verdict** using the `blind_pair.py` mapping:
   - The winner stays **incumbent** (completely untouched).
   - The loser is **discarded**.
4. **Weave the next challenger (if rounds remain):**
   - Inspect both images with `read_file` yourself and study the cold judge's
     `ALIVE IN WINNER`, `DEAD OR OFF IN LOSER`, and `STILL MISSING IN WINNER`.
   - Synthesize a **fresh from-scratch concept** for a new `image-generator`
     subagent that preserves the *underlying sources of life* discovered so far
     while testing a genuinely new angle, light, or spatial structure that
     addresses what is still missing or slightly staged. See
     [references/carpet-factory.md](./references/carpet-factory.md).

### 4. Handle Capacity Errors Cleanly

If `image-generator` returns a server capacity error (e.g. HTTP `503 UNAVAILABLE`
on `gemini-nano-banana-3`), retry at most once after a brief pause; if capacity
is still unavailable, stop cleanly, preserve the current surviving champion, and
report the capacity stop honestly.

### 5. Deliver the Final Champion

- **Copy to an upload-friendly visible directory.** `image-generator` saves
  images inside hidden dot-directories (e.g. `~/.gemini/...`) that browser
  upload file pickers hide by default, and Linux/GNOME file portals also omit
  `Desktop` from their sidebar. Unless the user gave an explicit output path,
  copy the surviving champion under a clean descriptive filename into
  `~/Pictures/` (falling back to `~/Downloads/` if `~/Pictures/` does not exist;
  never overwrite an existing file—append a short suffix if needed).
- Present the upload-ready file path with a clickable `file://` link (and open
  it in the user's image viewer if they asked to pop it open).
- Summarize the round-by-round evolutionary trajectory briefly (which candidate
  survived each round and what the cold judge spotted as alive vs. dead/missing)
  so the user can inspect any round or keep iterating from the champion.
