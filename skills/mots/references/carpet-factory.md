# Carpet Factory Principles (The Weaver's Guide)

In *A Foreshadowing of 21st Century Art* and *The Nature of Order*, Christopher
Alexander treated traditional Turkish carpet weaving as a paradigm of iterative
wholeness: each act of making tests whether a living structure becomes more
whole, more deeply a mirror of the human self.

In `mots`, **you** are the Weaver. Your job is to accumulate genuine insight
across rounds without falling in love with your own cleverness.

## 1. Why Discard-and-Reweave Beats Editing

Image editing is tempting because it feels incremental. In practice, iterative
in-place editing suffers from three failure modes:
- **Shadow and lighting fossils**: relighting an edited scene frequently leaves
  old shadows anchored to the removed light source.
- **Compositional lock-in**: if the subject is centered like an altar or cropped
  at an awkward edge, local edits cannot fix the underlying spatial wholeness.
- **Cumulative degradation**: repeated edit passes soften micro-texture and
  accumulate small synthetic artifacts.

Discarding the loser and spawning a **fresh `image-generator` subagent** from
scratch forces every new hypothesis to stand on coherent lighting, coherent
geometry, and honest physics.

## 2. Recurring AI-Slop Traps to Strip Out

Empirical runs with Gemini / Nano Banana 3 show a remarkably consistent gradient
of artificiality that a cold Mirror-of-the-Self judge catches almost every time:

1. **Ben Garrison over-labeling**: handwritten signs, Sharpie labels, or literal
   pun props ("THIS IS THE METAPHOR RIGHT HERE"). Strip them out; let the scene
   speak silently beside the text.
2. **Altar / shrine staging**: one lone heroic subject centered in an otherwise
   empty room under a theatrical Hollywood god-ray. Real places are probable,
   slightly off-center, and lived in.
3. **Performed human emotion**: figures tilting props outward toward the lens or
   acting out "nostalgia" for an invisible camera. Either make the human
   genuinely oblivious to the lens, or leave the foreground open so the *viewer*
   is the one standing in the room.
4. **Generic sterile props vs. lived-in craft**: sorted "category piles" (pure
   e-waste, pure office supplies) read as impersonal inventory. Real human life
   leaves worn surfaces, hand-marks, and ordinary personal debris mixed right
   into tools of work.
5. **Pinterest / vintage-shop art direction**: once you add personal warmth, the
   next failure mode is *curated nostalgia*—matching antique book stacks,
   artfully draped plaid blankets, wooden tennis rackets, vinyl crates all in
   one frame. Real truth usually needs plainer, uglier, unguarded ordinary
   leftovers.

## 3. How to Translate Judge Feedback Into a Fresh Weave

Read all three sections of the cold judge's verdict before writing the next
prompt:
- **Keep the structural roots of `ALIVE IN WINNER`**, not its literal pixels
  (e.g. if the judge loved "a real neighborhood outside the winter window" and
  "open floorboard space to stand", keep real outside context and breathing room
  while trying a fresh spatial layout).
- **Root out the class of failure in `DEAD OR OFF IN LOSER`** so you don't
  accidentally reintroduce it.
- **Aim directly at `STILL MISSING IN WINNER`** with a concrete, probable,
  physically grounded hypothesis—never by piling on buzzwords like "soulful" or
  "more wholeness". Describe real light, real gravity, real architecture, and
  ordinary human traces.

## 4. Keep Blinding Strict

- Always run `scripts/blind_pair.py` before calling `mots-judge`.
- Never reveal to `mots-judge` which candidate won earlier rounds, how many
  rounds have occurred, or what you tried to fix.
- Accept upsets immediately: if the cold judge discards a challenger you loved,
  or overturns a long-running incumbent, trust the blind call and learn from why.
