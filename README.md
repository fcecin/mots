# mots — Mirror of the Self Image Generation Skill

An iterative, blind-judged image generation skill for **Google Gemini / Antigravity** subscriptions, tested with **Nano Banana 3** (`gemini-nano-banana-3`).

Instead of accepting first-draft AI images or tweaking one flawed image in place, `mots` splits an Antigravity agent into **two separate roles**—a **Carpet Factory (Weaver)** and a **Cold Blind Judge**—and evolves an image across pairwise **A vs. B** discard-and-reweave rounds modeled on **Christopher Alexander's Mirror-of-the-Self test**.

---

## Christopher Alexander and the Mirror of the Self

**Christopher Alexander** (1936–2022) was an architect, builder, and theorist best known for *A Pattern Language*, *A Foreshadowing of 21st Century Art* (his study of early Turkish carpets), and his four-volume magnum opus *The Nature of Order* (*Book 1: The Phenomenon of Life* and *Book 2: The Process of Creating Life*).

A central claim of Alexander's life's work is that **degree of life (wholeness)** in physical things—rooms, buildings, doorways, woven carpets, photographs—is not merely arbitrary personal taste. Yet when you ask people *"which of these two do you like better?"*, their answers scatter wildly, polluted by fashion, status signaling, cleverness, and intellectualized opinions about what they think they are *supposed* to admire.

To cut beneath taste, Alexander introduced the **Mirror-of-the-Self test**. You place two candidates **A** and **B** side by side and ask a stripped-down, disarmingly direct question:

> *"Which of these two is a better picture of my own self—my true self, my wholeness, all my feelings, the eternal human condition—as a whole?"*

When people actually pause and answer *that* question—instead of asking which one is flashier, trendier, or more technically clever—Alexander found remarkably strong agreement across different observers. Used iteratively during making (*The Process of Creating Life*), pairwise Mirror-of-the-Self comparisons steer a work step by step away from deadness, theatricality, and ego toward quiet wholeness.

---

## Reverse-Engineering and Approximating the Human Soul

An AI does not *possess* a human soul. What a frontier multimodal model *does* possess is an extraordinarily dense, compressed representation **of** human expression—millions of candid photographs, paintings, rooms, films, stories, architectural spaces, and human reactions to what feels alive versus what feels staged, hollow, or cheap.

`mots` is an explicit experiment in **reverse-engineering and approximating the human soul and human preferences** by putting that latent model under strict structural discipline:

1. **Separate the Carpet Factory from the Chooser (zero bleed-over).**
   When the same agent that agonized over a prompt evaluates its own output, it rationalizes what it *intended* to see rather than what is actually on screen. In `mots`, the main agent drives the **Carpet Factory** (accumulating visual hypotheses and writing fresh prompts), while a **brand-new read-only `mots-judge` subagent** walks into the room completely cold on every single round.
2. **Strict visual blinding.**
   Before every comparison, [`skills/mots/scripts/blind_pair.py`](skills/mots/scripts/blind_pair.py) copies the two candidates to neutral filenames (`r<N>_img1.<ext>`, `r<N>_img2.<ext>`) in randomized or alternating slot order—stripping away prompt words, timestamps, and version suffixes (`_v3`, `_relight`) that would otherwise leak which image is the incumbent versus the newcomer.
3. **Discard and reweave—never edit.**
   Every round forces a hard binary choice (**Image 1** or **Image 2**, no ties). The winner stays **untouched**. The loser is **discarded completely**, and the replacement challenger is generated **from scratch** by a fresh `image-generator` subagent—guided only by the cold judge's diagnosis of what felt alive in the winner, what felt dead or false in the loser, and what is still missing even in the winner. Never editing avoids lighting/shadow fossils, compositional lock-in, and cumulative artifacts.
4. **Non-regression by construction.**
   Because the incumbent defends its crown blind against every new challenger, a "fix" that solves one surface critique while accidentally losing deeper warmth or spatial wholeness gets **rejected by the cold judge**, preserving the truer image.

---

## Verified Walkthrough (Antigravity + Nano Banana 3)

Tested live on **Google Antigravity CLI** (`agy 1.5.28`) with **Gemini 4 Neon** running the Weaver and Cold Judge roles and **Nano Banana 3** (`gemini-nano-banana-3`) behind Antigravity's built-in `image-generator` subagent.

**Original quote the image had to live beside:**

> *"2027 has begun and we will look back at our methods and our identities as these software-masonry types the same way we look at a box full of dusty 80's/90's technology in our mom's attics."*

Earlier manual drafts had already failed in classic AI-image ways (giant "Ben Garrison" Sharpie labels on boxes, a literal bricklayer's trowel, and an empty-barn "altar" spotlight). Starting from two plausible attic photographs (**A** and **B**), five blind cold-judged rounds ran autonomously:

| Round | Blind Matchup | Cold Judge Winner | What the Cold Judge Caught |
| :---: | :--- | :---: | :--- |
| **1** | `B` (kneeling man lifting keyboard) vs. `A` (empty cluttered attic with gable window) | **A** | Discarded `B` because the man tilted the keyboard *outward toward the camera lens* like an actor performing nostalgia on a dressed set; `A` left room for the viewer to stand quietly in the hush. Diagnosed `A` as still feeling like sterile e-waste with a contradictory off-camera shadow. |
| **2** | `A` vs. `C` (fresh weave: winter window, older timber attic, worn craft tools) | **C** | Discarded `A` as an itchy, airless crawlspace with harsh off-camera shadows. Kept `C` for its pale winter daylight and breathing room—while catching set-dressing (objects propped upright toward the lens, tidy little stacks of books balanced on a floor-level VCR). |
| **3** | `D` (fresh weave: oblique 50mm angle, real gravity inside box, neighborhood houses outside) vs. `C` | **D** | Discarded `C` as a sealed-off theatrical diorama. Kept `D` because the window opened onto real winter trees and neighboring houses where time is still moving, and the hardware lay flat under real gravity—while noting the box still looked too cleanly sorted as pure computer-museum gear. |
| **4** | `D` vs. `E` (fresh weave: mixed lived-in personal debris—coat in dry-cleaning plastic, spiral pad, mug, flannel, winter clapboard houses) | **E** | Discarded `D` (box shoved and cropped at bottom-right; roof rafters breaking awkwardly into a flat wall). Kept `E` for its whole intact box on open floorboards, honest timber carpentry, dry-cleaning coat in the shadows, and genuine tenderness—while noting a hint of curated nostalgia props (tennis racket, vinyl crate). |
| **5** | `F` (fresh weave: stripped out vintage props for box fan, duffel bag, plastic bin) vs. `E` | **E** *(defended)* | **Non-regression in action.** Stripping the props in `F` accidentally stranded the box on an empty floor and flattened its contents into a spotless product flat-lay. The cold judge rejected the regression and preserved **`E`** as the 5-round champion. |

### Final Surviving Champion (`E`, Round 4 — Defended in Round 5)

![Surviving Mirror-of-the-Self champion after 5 blind rounds on Nano Banana 3](examples/attic-2027/r4_e.jpg)

### Evolutionary Sequence (`A` → `E`, plus rejected `B` and `F`)

| Starting Pair (Round 1) | Mid-Evolution (Rounds 2 & 3) | Final Challenge (Round 5) |
| :---: | :---: | :---: |
| ![A — Round 1 winner](examples/attic-2027/r1_a.jpg)<br>**A** *(won R1, lost R2)* | ![C — Round 2 winner](examples/attic-2027/r2_c.jpg)<br>**C** *(won R2, lost R3)* | ![E — Final Champion](examples/attic-2027/r4_e.jpg)<br>**E** *(won R4, defended R5)* |
| ![B — Round 1 loser](examples/attic-2027/r1_b.jpg)<br>**B** *(discarded R1: performed nostalgia)* | ![D — Round 3 winner](examples/attic-2027/r3_d.jpg)<br>**D** *(won R3, lost R4)* | ![F — Round 5 loser](examples/attic-2027/r5_f.jpg)<br>**F** *(discarded R5: spotless flat-lay regression)* |

---

## Requirements

- **Google Antigravity** (CLI, Desktop App, or IDE) with a Google Gemini / Antigravity subscription that has access to the built-in `image-generator` subagent (tested with **Nano Banana 3** / `gemini-nano-banana-3`, rolling out on personal Google Accounts since December 2026).
- **Python 3.9+** (standard library only; zero third-party dependencies).

## Installation

Clone this repository and link the skill into `~/.agents/skills/mots` (automatically discovered by Antigravity CLI and App without modifying your global `GEMINI.md`):

```bash
git clone https://github.com/fcecin/mots.git
cd mots
./install.sh
```

Check status or uninstall cleanly at any time:

```bash
./install.sh status
./install.sh uninstall
```

To also link into an explicit `~/.gemini/config/skills` directory if your environment uses one:

```bash
./install.sh --gemini-skills-dir ~/.gemini/config/skills
```

## Usage

In a new Antigravity session, invoke the skill naturally or by name:

- `"Use the mots skill to generate a 16:9 image for this quote: ..."`
- `"/mots generate a header image for an essay on leaving old tools behind — run 5 rounds and pop open the winner"`

What happens automatically:
1. The main agent defines the read-only `mots-judge` subagent ([`skills/mots/references/judge-prompt.md`](skills/mots/references/judge-prompt.md)).
2. It weaves an initial pair (**A** and **B**) from two genuinely distinct hypotheses via fresh `image-generator` subagents.
3. For each round (4–5 by default), it blinds the pair with [`skills/mots/scripts/blind_pair.py`](skills/mots/scripts/blind_pair.py), spawns a fresh cold `mots-judge`, keeps the winner untouched, discards the loser, and weaves a brand-new challenger from scratch informed by what the judge diagnosed as alive vs. dead/missing.
4. It copies the surviving champion to an upload-friendly location (`~/Pictures/`
   by default, falling back to `~/Downloads/`—avoiding hidden `.gemini/` artifact
   folders and `Desktop`, which Linux/GNOME upload pickers omit from their
   sidebar) unless you specify a custom output path, and presents the
   round-by-round evolutionary summary.

## Repository Structure

```text
mots/
├── README.md
├── LICENSE
├── install.sh                            # Wrapper for skills/mots/scripts/install.py
├── examples/attic-2027/                  # Verified 5-round Nano Banana 3 walkthrough images
├── skills/mots/
│   ├── SKILL.md                          # Antigravity skill entrypoint
│   ├── references/
│   │   ├── judge-prompt.md               # Cold Mirror-of-the-Self judge prompt & invocation contract
│   │   └── carpet-factory.md             # Weaver principles & anti-slop failure modes
│   └── scripts/
│       ├── blind_pair.py                 # Blinds candidate filenames & slot order per round
│       └── install.py                    # Stdlib symlink installer (install / status / uninstall)
└── tests/
    └── test_mots.py                      # Offline unit tests (frontmatter, links, blinding, installer)
```

## Offline Checks

```bash
bash -n install.sh
python3 -m unittest discover -s tests -v
```

## Honest Limitations

- **Approximation, not an actual soul.** The cold judge probes a frontier multimodal model's learned approximation of human wholeness and preference. It catches an astonishing amount of AI slop—performed gestures, shrine spotlights, fake shadows, Pinterest prop curation—but your own eyes remain the final Mirror of the Self.
- **Quota and capacity.** Running 4–5 discard-and-reweave rounds invokes `image-generator` 5–6 times plus 4–5 cold multimodal judge subagents. Under heavy load, `gemini-nano-banana-3` can return transient HTTP `503 UNAVAILABLE` capacity errors; the skill instructs the agent to stop cleanly and preserve the current surviving champion rather than looping blindly.

## License

[MIT](LICENSE)
