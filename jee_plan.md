# JEE Plan — Class 11–12 Physics, Chemistry, Maths

**Working on JEE? Start here.** A new session reads this file and `CLAUDE.md` (the notes standard), then does the
first unticked item under *Progress*. Tick it when done, with the date, and add anything a later session must know to
*Learnings*. `PLAN.md` covers classes 2–10 only.

## Resume here (written 2026-12-24, for a new main session)

**State.** Rounds 1 to 7 are written, reviewed and corrected. Nothing is running and nothing is scheduled.

**Next**
1. Round 8 is **proposed** below (table and points in *D. Full run*). **Wait for the user's go-ahead**, then run it as described here.
2. After round 8: propose round 9 in the same way.

**How a round runs.** You are the orchestrator.
1. *Before:* call `get_usage`. Work in a worktree of an up-to-date `main`. Run `preview_start` with the name `static` (port 8000).
   Make the Python environment for `tools/verify/` if it is missing: `python3 -m venv .venv && .venv/bin/pip install rdkit sympy`.
2. *Start:* round 7 used **nine writing threads, one per chapter, three at a time** (the user's choice): each starts with a clean memory, and a limit cuts off at most one chapter each.
   Before that: three child sessions, one per subject, with `start_session`: "fresh", `use_worktree: false`, so that they share this worktree. The brief names the
   chapters, points to §9 and the approved sample, and gives the chapter points. Switch Remote Control on for each and confirm "on".
   The app refuses new sessions on a scheduled turn. Then put up cards and wait for the user's word.
   It also refuses them from a project thread (round 5). There the project's coordinator starts the three writing threads, and only it can wake them: tell it each time a
   fixes file is ready. Give the writers a common brief file and marker files (`READY_TAG.md` when a chapter is written, `FIXED_TAG.md` when it is corrected).
   **Everything a round saves goes into `tmp/round<N>/` of the round's own worktree** (`brief.md`, `STATUS.md`, `ready/`, `fixes/`, `reviews/`, `done/`). Git ignores it. Saving into the main checkout
   (`tmp/jee-progress/`) asks the user for permission every time, so only read there. This also holds where a line below still names `tmp/jee-progress/`.
3. *While they write:* a child finishes one chapter with its Done note before the next. Review finished chapters straight away, at most **three
   reviewer agents at once**. Children do review fixes between chapters.
4. *Review a chapter:* `python3 tools/jee_blind.py class11/physics/7.gravitation OUTDIR` makes the question paper, and the key in `OUTDIR/keys/`.
   Copy `tools/jee_reviewer.md` there as `REVIEWER.md`, and start one general-purpose agent. Tell it the TAG, the folder, the repo root, the two file
   names, and what to look at hardest in that chapter. Save the report in `tmp/round<N>/reviews/`.
5. *Look at the figures yourself:* `tools/fig-sheet.html?dir=class11/physics/7&s=0` (then s=1, 2, ...), desktop size only.
6. *Fix:* write the checked findings to `tmp/round<N>/fixes/fixes_TAG.md`; the children look there after each chapter. A child whose turn has ended
   needs a message. Or make small corrections yourself, which costs less. Check each finding first; a
   reviewer can be wrong. **Solve every replaced test question yourself.**
7. *Finish:* all checks of §9, whole class in `render-check.html?only=class11/`, tick this plan, stage, show the list and **ask before commit and push, each time**.
   Then switch Remote Control off and archive the children.

**Usage (Pro plan).** Round 7 took about 4 to 5 points of the weekly limit per chapter, with its review. One round, writing and reviews, took about 25-40 points of the weekly limit and two or three 5-hour windows. A limit stops all sessions at
once, but what is on disk is safe: send each one a message that says what is on disk and what is left. Restart after a 5-hour reset with a one-shot `CronCreate` in the
main session, **only if the user asks for it again**; keep the laptop awake and the app open.

**Where things are.** Done notes and review reports are not in git. Rounds 1 to 5: main checkout, `/Users/ranjeet/Downloads/shambhvi/tmp/jee-progress/`.
Round 6: worktree `.claude/worktrees/jee-round-6/tmp/round6/`. Round 7: worktree `.claude/worktrees/jee-round-7/tmp/round7/` (keep both worktrees until these are copied).
The books are in `/Users/ranjeet/Downloads/shambhvi/ncert_books/`.

## Progress

| Stage | State |
|---|---|
| A. Plan, decisions, source books | ✅ done 2026-12-15 |
| B. Site setup | ✅ done 2026-12-15 |
| C. Three sample chapters, then the user's approval | ✅ done 2026-12-15 |
| D. Full run: the other 84 chapters, in rounds | 🔄 rounds 1 to 7 done, 2026-12-24; round 8 proposed |
| E. Mock papers (about 5 Main, 3 Advanced) | ⬜ later |

Chapters finished: **66 of 87** (74 NCERT + 13 JEE-only).

### B. Site setup
- [x] Copy brought up to date with `main` (71 commits)
- [x] 12 pages (`class11-*.html`, `class12-*.html`), home-page cards, syllabus maps, empty test lists
- [x] Typeset maths and chemistry on class 11–12 pages (`assets/js/math.js`)
- [x] JEE question types and JEE marking in the tests (see §5)
- [x] Checkers and pre-commit hook know Physics and Chemistry; notation, equation and display checks (see §7)
- [x] Setup committed and pushed
- [x] Merged the useful parts of an older separate JEE plan (user, 2026-12-15): formulas work offline, figures in test
  questions, "When it breaks down" notes, Advanced-only topics checked against the official syllabus (§3)

### C. Sample chapters (three child sessions, in parallel)
- [x] Maths: class 11 Ch 10 *Conic Sections*, with `tools/figures/plot.py`
- [x] Physics: class 11 Ch 5 *Work, Energy and Power*, with `tools/figures/phys.py`
- [x] Chemistry: class 12 Ch 6 *Haloalkanes and Haloarenes*, with `tools/figures/org.py`
- [x] Checked and blind-reviewed: all 120 test answers matched, no wrong final answer
- [x] **Approved by the user 2026-12-15**, with no changes asked for. Length (about 19,000-20,500 words) and the asymptotes
  section were raised and accepted. The three are the `PILOTS` for `math-jee`, `physics-jee`, `chemistry-jee`

### D. Full run
Rounds of 3–4 sessions, one block each, one block per subject where possible. Tick each chapter in the table in §6.
A session takes about three chapters, so one usage limit doesn't cut off too much. Every session follows §9.

| Round | Maths | Physics | Chemistry | State |
|---|---|---|---|---|
| 1 | Class 11: 1, 2, 4 | Class 11: 1, 2, 3 | Class 11: 1, 2, 5 | ✅ 2026-12-16. All 9 blind-reviewed (360 of 360 test answers match; reports in `tmp/jee-progress/reviews/`), fixed, rechecked and committed; sessions archived |
| 2 | Class 11: 5, 6, 7 | Class 11: 4, 6, 7 | Class 11: 6, 7, ★10 | ✅ 2026-12-22. All 9 blind-reviewed (360 of 360 test answers match), fixed and rechecked; sessions archived |
| 3 | Class 11: 8; class 12: 1, 3 | Class 11: 8, 9, 10 | Class 12: 1, 2, 3 | ✅ 2026-12-22. All 9 blind-reviewed (360 of 360 test answers match), fixed and rechecked |
| 4 | Class 11: 3; class 12: 4, 12 | Class 11: 11, 12, 13 | Class 11: 3; class 12: ★13, ★14 | ✅ 2026-12-22. All 9 blind-reviewed (360 of 360 test answers match), fixed and rechecked |
| 5 | Class 11: 9, 11; class 12: 2 | Class 11: 14, ★15; class 12: 1 | Class 11: 4; class 12: 4, 5 | ✅ 2026-12-23. All 9 blind-reviewed (360 of 360 test answers match), fixed and rechecked |
| 6 | Class 11: 12; class 12: 5, 6 | Class 12: 2, 3, 4 | Class 11: ★11, ★12; class 12: ★11 | ✅ 2026-12-23. All 9 blind-reviewed (every one of the 360 test keys right), fixed and rechecked |
| 7 | Class 12: 7, 8, 9 | Class 12: 5, 6, 7 | Class 11: 8, 9; class 12: 7 | ✅ 2026-12-24. All 9 blind-reviewed, fixed and rechecked. Nine writing threads, one per chapter, in three waves of three |
| 8 | Class 12: 10, 11; class 11: 13 | Class 12: 8, 9, 10 | Class 12: 8, 9, 10 | ⬜ **proposed 2026-12-24, waits for the user's go-ahead** |

**Round 8, points for each chapter** (besides §9). It finishes Vectors and 3D, Electricity and magnetism, and Optics, and goes on with the organic strand.
- **Before the round:** look on jeeadv.ac.in again for the JEE Advanced 2027 syllabus. Check every chapter's scope in both PDFs and in the current book.
- **Maths 10 Vector Algebra (class 12):** dot and cross product with their geometry; the triple product: check both PDFs before labelling it. Match class 11 Ch 11 and Physics 2 and 3 (class 11).
- **Maths 11 Three Dimensional Geometry (class 12):** lines in space, shortest distance; planes only as far as the PDFs name them. Figures from exact coordinates.
- **Maths 13 Statistics (class 11):** mean deviation, variance, and what shifting and scaling do to them. n or n − 1: say which, once.
- **Physics 8 Electromagnetic Waves:** displacement current with Ch 4 and 7; directions of E, B and travel asserted in the figure script; the spectrum with one set of limits.
- **Physics 9 Ray Optics:** the largest chapter of the round. One sign convention in every example; every ray drawn by calculation, not by eye. Instruments: how they work, not only how they look.
- **Physics 10 Wave Optics:** path difference and phase kept apart; where the simple fringe formula fails; polarisation: check both PDFs.
- **Chemistry 8 Aldehydes, Ketones and Carboxylic Acids (class 12):** match the mechanisms and the iodoform wording of Ch 7. Conditions for aldol, Cannizzaro and haloform; acid strengths against data.
- **Chemistry 9 Amines (class 12):** order of basic strength in water and in the gas apart, against data; diazonium salts; match class 11 Ch 8.
- **Chemistry 10 Biomolecules (class 12):** sugars drawn by script with every centre checked; open and ring forms; what Main and Advanced each name.

**Round 7, points for each chapter** (besides §9). It finishes Calculus, goes on with Electricity and magnetism, and starts the organic strand.
- **Before the round:** look on jeeadv.ac.in again for the JEE Advanced 2027 syllabus (not out on 2026-12-23).
- **Maths 7 Integrals (class 12):** the largest chapter of the round. Every antiderivative checked by differentiating it in the verify script. Domain and absolute value in log |x|; a constant on each piece of
  the domain. A substitution in a definite integral must fit the whole interval (tan x/2 across π). The definite integral as a limit of sums is Advanced. Properties with their proofs, not as a list.
- **Maths 8 Application of Integrals (class 12):** areas below the axis and between crossing curves: where does the sign change? Every region drawn from exact points. Use Conic Sections (class 11 Ch 10).
- **Maths 9 Differential Equations (class 12):** order and degree, and when the degree isn't defined. Solutions lost when dividing by a function of y. Say on which interval a solution holds.
  Check both PDFs before labelling Bernoulli's equation, exact forms and orthogonal curves.
- **Physics 5 Magnetism and Matter:** short in the current book: list from both PDFs what JEE still names (earth's magnetism, hysteresis). Match M, B and the torque with Ch 4; H and M in one unit system.
- **Physics 6 Electromagnetic Induction:** one sign rule for Lenz's law, asserted in the figure script. Moving rods: which end is positive, who does the work. Self and mutual inductance with their conditions.
- **Physics 7 Alternating Current:** LR and RC circuits with d.c. are Advanced and belong here (Ch 3 has only the capacitor's end states). Peak and rms values kept apart; phasors to scale; resonance and power factor.
- **Chemistry 8 Organic Chemistry: Basic Principles (class 11):** some pages have no text layer: render them. Current IUPAC names, isomers counted by script. Electron effects with their limits; curved arrows start at
  electrons. E,Z and R,S naming only as far as the syllabus goes. Haloalkanes (class 12 Ch 6) is already written: match its words and arrows.
- **Chemistry 9 Hydrocarbons (class 11):** mechanisms with the conditions; Markovnikov's rule through the stability of the cation, and the peroxide effect only for HBr. Conformations drawn from coordinates. Aromatic: the
  4n + 2 rule with its conditions, and directing effects.
- **Chemistry 7 Alcohols, Phenols and Ethers (class 12):** acid strength with reasons and values; tests that tell alcohols apart; rearrangements; which C–O bond HI breaks and why. Match class 12 Ch 6.

**Round 6, points for each chapter** (besides §9). It starts Calculus, goes on with Electricity and magnetism, and does the main-group elements.
- **Before the round:** look on jeeadv.ac.in for the JEE Advanced 2027 syllabus. All three Chemistry chapters depend on it. If it is out, save it in `ncert_books/jee/` and compare it with §3.
- **Maths 12 Limits and Derivatives (class 11):** left and right limits first; proofs of sin x / x and of the exponential and logarithm limits, with their conditions. Derivative from first
  principles. L'Hospital's rule is Advanced and belongs to class 12: point ahead, don't use it.
- **Maths 5 Continuity and Differentiability (class 12):** continuous but not differentiable, with figures. Inverse trigonometric derivatives must use the branches of class 12 Ch 2.
  Check both PDFs for the intermediate value property, Rolle's and Lagrange's theorems and L'Hospital's rule before labelling them. State the conditions each time.
- **Maths 6 Application of Derivatives (class 12):** the test for the greatest value includes end points and points with no derivative. "Increasing" with f′ = 0 at single points. Tangents and
  normals: check whether the current book still has them.
- **Physics 2 Electrostatic Potential and Capacitance:** match signs and dipole direction with Ch 1. Say each time whether the battery stays connected. Lost energy when charge is shared.
  Work done by the outer agent against work done by the field.
- **Physics 3 Current Electricity:** one sign rule for Kirchhoff's laws, kept in every example. Drift speed against signal speed. Meter bridge and potentiometer: theory here if the syllabus names it,
  the experiments in class 12 ★15.
- **Physics 4 Moving Charges and Magnetism:** directions of every cross product asserted in the figure script. Ampere's law only with the symmetry stated. Cyclotron: check both PDFs.
- **Chemistry ★11 Hydrogen and ★12 s-Block Elements (class 11):** JEE Advanced only, no NCERT chapter; the Exemplar units give the exercises. A source for every value. Match class 11 Ch 3 and 4.
- **Chemistry ★11 p-Block Elements (class 12):** the largest chapter of the round. Main needs general trends, Advanced also preparation, properties and uses of named compounds. Write it last.
  Structures of oxoacids and xenon compounds drawn by script, every equation balanced, match class 11 Ch 4 and class 12 Ch 4.

**Round 5, points for each chapter** (besides §9). It finishes Trigonometry, Coordinate geometry, Mechanics, and Oscillations and waves.
- **Maths 2 Inverse Trigonometric Functions (class 12):** principal value branches, each with its reason; when sin⁻¹(sin x) = x fails; conditions of every sum formula.
  Link to class 12 Ch 1 (inverse functions) and class 11 Ch 3.
- **Maths 9 Straight Lines (class 11):** the current book has less than JEE needs: check both syllabus PDFs for families of lines, bisectors, reflection and the
  centres of a triangle. Upright lines have no slope: say so in each rule. Conic Sections (Ch 10) is already written: match its notation.
- **Maths 11 Three-Dimensional Geometry (class 11):** short in the book. Leave lines and planes to class 12 Ch 11.
- **Physics 14 Waves:** match the phase and sign convention of Ch 13. Beats, standing waves, end correction. The Doppler effect is named only by Advanced. Speed of sound uses γ
  from Ch 11 and 12.
- **Physics ★15 Experimental skills (class 11):** list the experiments of both PDFs first. Link to Ch 1 for errors, to Ch 13 (A² against t), and to Ch 8, 9, 10 and 14; don't
  repeat them. There is no NCERT chapter, so settle the source of the exercises first.
- **Physics 1 Electric Charges and Fields (class 12):** vectors and signs in every force; symmetry stated before each use of Gauss's law; field lines drawn to scale.
- **Chemistry 4 Chemical Bonding (class 11):** match Ch 3 on electronegativity and radii. Shapes from VSEPR and their limits; molecular orbital order changes after N₂.
- **Chemistry 4 d- and f-Block (class 12):** a source for every value; exceptions with reasons (Cr, Cu, Zr and Hf). Match Ch 3 on 4f and 5d shielding.
- **Chemistry 5 Coordination Compounds (class 12):** current IUPAC names; isomers drawn and counted by script; crystal field splitting with its limits.

**Round 4, points for each chapter** (besides §9). It finishes Algebra, Heat and Physical Chemistry.
- **Maths 4 Determinants (class 12):** link to Matrices (class 12 Ch 3), which leaves determinants to this chapter. Say why each property holds. Systems of
  equations: one, none or infinitely many solutions, with the case |A| = 0 done in full.
- **Maths 12 Linear Programming (class 12):** not in either JEE syllabus, so a full board chapter. Say why the best value is at a corner, and what changes when
  the region has no bound.
- **Maths 3 Trigonometric Functions (class 11):** general solutions are Advanced. Properties of triangles: check both syllabus PDFs before labelling them. Lost and extra
  solutions after squaring or dividing.
- **Physics 11 Thermodynamics:** one sign convention for work, and say how it differs from Chemistry 5. Carnot efficiency is Advanced. State when each formula
  holds (ideal gas, quasi-static).
- **Physics 12 Kinetic Theory:** match class 11 Chemistry ★10 on molecular speeds. Degrees of freedom and where the classical picture fails.
- **Physics 13 Oscillations:** damped and forced oscillations and resonance are Advanced. Small-angle limit of the pendulum. Use Ch 8 and 9 for springs from
  wires and for floating bodies.
- **Chemistry 3 Periodicity (class 11):** give a source for every value; exceptions with their reasons.
- **Chemistry ★13 Solid State and ★14 Surface Chemistry (class 12):** JEE Advanced only, no NCERT chapter; the Exemplar units give the exercises. Check
  the Advanced PDF for the exact scope. Surface Chemistry must match the catalysis part of class 12 Ch 3.

**Round 3, points for each chapter** (besides §9). Physics ★15 waits until Waves and Heat are written, because its experiments use them.
- **Maths 8 Sequences and Series (class 11):** AM ≥ GM with proof and its equality case; sums of n, n², n³ (Advanced names them), telescoping and
  arithmetic-geometric series. Infinite GP only for |r| < 1, and say why.
- **Maths 1 Relations and Functions (class 12):** class 11 Ch 2 points here, so teach one-one, onto, composition, inverse and equivalence relations, and how to
  count one-one functions, onto functions and equivalence relations. Don't repeat class 11 Ch 2.
- **Maths 3 Matrices (class 12):** elementary row and column operations are Advanced. AB ≠ BA and AB = O without A or B zero, each with an example. Leave
  determinants to Ch 4.
- **Physics 8 Mechanical Properties of Solids:** true limits of Hooke's law; stress is not a vector; energy in a stretched wire; a wire under its own weight.
- **Physics 9 Mechanical Properties of Fluids:** state the conditions of Bernoulli's equation each time (steady, no viscosity, along a streamline). Gauge and
  absolute pressure. Drop, bubble and capillary rise. Advanced leaves out Poiseuille's equation.
- **Physics 10 Thermal Properties of Matter:** Kirchhoff's, Wien's and Stefan's laws are Advanced. Newton's cooling only for small differences. Keep kelvin and
  Celsius differences apart. Series and parallel conduction.
- **Chemistry 1 Solutions (class 12):** molality against molarity on heating; van 't Hoff factor with its degree of dissociation or association; Raoult's law and
  deviations explained by forces. Vapour pressure must match class 11 ★10.
- **Chemistry 2 Electrochemistry (class 12):** one sign convention (reduction potentials), n in the Nernst equation checked against the equation. Match ΔG and K in
  class 11 Ch 5 and 6, and don't repeat the electrode part of class 11 Ch 7. Units of conductivity.
- **Chemistry 3 Chemical Kinetics (class 12):** rate of reaction against rate of one substance (which k is meant); order is found by experiment; pseudo-first order.

**Round 2, points for each chapter** (besides §9):
- **Physics 4 Laws of Motion:** pulleys and constraints, friction (two-block problems), level and banked roads, pseudo forces. Every free-body
  diagram shows all the forces on one body, from the right points. Don't repeat Ch 3's projectiles and relative motion.
- **Physics 6 Rotation:** Advanced also names point masses hitting rigid bodies. Derive the moments of inertia used. State the point or axis for
  every torque and angular momentum, and when tau = I alpha may be used.
- **Physics 7 Gravitation:** several pages have no text layer: render them with `pdftoppm`. Keep the sign of potential energy right.
- **Chemistry 6 Equilibrium:** state and check the assumption behind each approximation. Keep one convention for the units of K. Link to delta G in
  Ch 5 and match its notation. Give a source for each Ka, Kb and Ksp, the book's tables first.
- **Chemistry 7 Redox:** oxidation number, balancing by both methods in acid and base, redox titrations (not those of Ch 1), electrode potentials as far
  as the book goes. The verify script checks that every equation balances in atoms and charge.
- **Chemistry ★10 States of Matter:** JEE Advanced only, no NCERT chapter. Scope: the Advanced syllabus PDF and the Exemplar unit of that title, whose
  questions are the exercises. Advanced leaves out Poiseuille's equation.
- **Maths 5 Linear Inequalities:** not in either JEE syllabus, so a full board chapter. The JEE part uses it as a tool (modulus, rational and quadratic inequalities,
  sign line) and doesn't repeat Ch 2 and Ch 4 J9.
- **Maths 6 Permutations and Combinations:** say why order matters or not in each question. Gaps, groups, identical things, circles, derangements. Check
  every count by listing in the verify script.
- **Maths 7 Binomial Theorem:** board part as in the current book. JEE: general and middle term, greatest term, coefficient sums, remainders. Don't assume calculus.

## How we work (agreed 2026-12-15)

- **This plan's main session is the orchestrator.** It starts one child session per block ("Physics: Mechanics"), directly,
  with no subject-level sessions in between. At most 3–4 run at once, because more burn the usage limit and stop half-way.
- Big blocks are split in two: Algebra (11 chapters), Mechanics (10), and others if a session runs long.
- Children share the orchestrator's worktree and have Remote Control switched on. Each touches only its own chapters' files:
  notes, tests, figure script, figures.
- **Children never commit, and never edit** this file, `PLAN.md`, `CLAUDE.md`, the manifests, `tools/notes_coverage.json`,
  the shared figure helpers (after the samples), `assets/js` or `assets/css`. They write `tmp/jee-progress/<class>_<subject>_<ch>.md`
  with: what was counted, what was checked, differences from the answer key, learnings, and any helper change they need.
- The one exception: `python3 tools/jee_add.py <path> CHECK EXERCISES "what was counted"` adds a finished chapter to the
  manifests and the coverage file safely while other sessions run.
- RDKit and SymPy live in `.venv` (gitignored; `python3 -m venv .venv && .venv/bin/pip install rdkit sympy`). Use them only in
  `tools/verify/` scripts, run with `.venv/bin/python`. Figure scripts stay plain Python, because the commit hook runs them.
- The orchestrator runs every check in §7, ticks this file, asks the user, then commits
  and pushes once. It then switches Remote Control off and archives the children.
- Physics notes explain any calculus they use, so Physics doesn't have to wait for Maths.
- File names: `<ch>.<short-name>.md` and the same name `.json`. JEE-only chapters take the next free number:
  class 11 Physics 15; class 12 Physics 15; class 11 Chemistry 10 States of Matter, 11 Hydrogen, 12 s-Block Elements,
  13 Environmental Chemistry; class 12 Chemistry 11 p-Block Elements, 12 Practical Chemistry, 13 Solid State,
  14 Surface Chemistry, 15 Isolation of Metals, 16 Polymers, 17 Chemistry in Everyday Life.

---

## 1. What JEE is

**JEE (Joint Entrance Examination)** is India's national entrance exam for engineering colleges.
It has two stages.

| | **JEE Main** | **JEE Advanced** |
|---|---|---|
| Run by | NTA (National Testing Agency) | One of the IITs, in turn |
| Who sits it | Anyone who has passed class 12 with PCM (about 12–14 lakh students) | Only the top ~2.5 lakh in JEE Main |
| Gives entry to | NITs, IIITs, other government colleges. It is also the gate to Advanced | The IITs |
| When | Twice a year (January and April). The better score counts | Once a year, about May–June |
| Mode | Online (computer-based), 3 hours | Online, **two papers** of 3 hours each, on the same day |
| Questions (Paper 1, B.E./B.Tech.) | 75: 25 per subject. In each subject, 20 single-correct MCQs and 5 numerical-answer questions | The pattern changes every year. Usual types: single-correct, **multiple-correct** (partial marks), numerical or integer answer, **paragraph-based**, **match the following** |
| Marking | +4 for a right answer, −1 for a wrong one, 0 if left blank. Total 300 | Different for each question type. Multi-correct gives partial marks, and a wrong option can give a negative mark |
| Syllabus | Published by NTA. Close to NCERT class 11 + 12 | Published by the IITs. NCERT plus some extra topics, with much deeper problems |

**What each stage tests:**
- **Main** tests **speed and accuracy** on standard ideas. You get about 2.4 minutes per question,
  and you lose a mark for each guess that is wrong.
- **Advanced** tests **deep understanding**. One problem can join two or three ideas, and you
  cannot solve it from memory. This is why the repo's rule of **teaching *why*, not just *how***
  matters most for JEE.
- **School boards** (CBSE class 12) also use the NCERT books. The same notes help with boards too.

> **Rules change every year.** The JEE Main 2027 syllabus and bulletin are saved in `ncert_books/jee/` and checked (§3).
> For JEE Advanced we use the official 2026 syllabus (saved there too), which says it is unchanged from 2025. Look again on
> jeeadv.ac.in for the 2027 one before starting Chemistry's inorganic block.

### When this matters for us

The student is in class 7 now (2026–27). She would be in class 11 in **2030–31** and sit JEE in
**2032**. This means:
- **The NCERT class 11–12 books will probably change before then.** NCERT has announced new
  Physics, Chemistry and Maths books for classes 11–12 from about 2026–28. Anything written now
  against the current books may need to be reordered later.
- **So the chapter list is keyed to the JEE syllabus topics**, which stay much more stable than
  book chapter numbers. Each notes file says which current NCERT chapter it covers. When the new
  books come out, we change the manifest order and the mapping, not the content.
- There is no hurry. A pilot and a slow, steady build-out are fine.

---

## 2. What we build (same shape as class 5–10)

Each class (11, 12) has **three subjects: Physics, Chemistry, Maths**. Each subject has the same
**two things** as the lower classes:

1. **Notes**: detailed teaching notes for each chapter, written to **the notes standard in
   `CLAUDE.md`**. That means they stand alone, explain *why*, have drawn figures, solve every
   question step by step, put answers behind **Show answer**, and end with "In a nutshell" and
   "Top traps".
2. **Tests**: self-marking **4-level tests**, 10 questions per level, for each chapter. For JEE,
   each level matches a real target:

   | Level | Target | Style |
   |---|---|---|
   | 🟢 Simple | NCERT / board level | Direct use of one idea |
   | 🟡 Hard | JEE Main, standard | One idea, used in a less obvious way, timed thinking |
   | 🟠 Harder | JEE Main, hard / Advanced, easy | Two ideas joined, numerical answers, common traps |
   | 🔴 Hardest | JEE Advanced | Multi-concept, multi-correct, paragraph and match-type |

Two additions that JEE needs. The user agreed to both on 2026-12-15 (see §8), although
`CLAUDE.md` says "no other page types":
- **JEE-only chapters** for syllabus topics that NCERT dropped in the 2023 rationalisation but JEE
  still asks about (for example, p-block groups 13–18 in Chemistry for Main, and the experimental
  skills units). They are still *notes + tests*, just with no NCERT chapter behind them.
- **Full mock papers** (75 questions, 3 hours, +4/−1, all three subjects mixed). This would be a
  new page type. It is the one thing chapter tests cannot copy: timing, choosing which questions
  to skip, and moving between subjects.

### Files and pages

Same pattern as now, with one folder for each subject:

| What | Path |
|---|---|
| Physics notes / tests | `content/class<N>/physics/*.md` · `content/class<N>/physics-tests/*.json` |
| Chemistry notes / tests | `content/class<N>/chemistry/*.md` · `content/class<N>/chemistry-tests/*.json` |
| Maths notes / tests | `content/class<N>/math/*.md` · `content/class<N>/tests/*.json` (as now) |
| Pages | `class<N>-physics.html`, `class<N>-physics-tests.html`, `class<N>-chemistry.html`, `class<N>-chemistry-tests.html`, `class<N>-math.html`, `class<N>-tests.html` |
| Figures | `tools/figures/class<N>_<subject>_<ch>.py` → `assets/img/class<N>/<subject>/<ch>/*.svg` |
| Books | `ncert_books/class_11/`, `ncert_books/class_12/` (gitignored), `ncert_books/jee/` for the bulletins |

From class 11, Science is split into Physics, Chemistry and Biology, just as NCERT does. We do
Physics and Chemistry. **No Biology**, because JEE does not test it.

---

## 3. Chapter map (current NCERT books)

**Checked 2026-12-15:** all 74 chapters below match the contents pages of the books now on
ncert.nic.in (Reprint 2026-27, the current books). Press reports say new class 11 books arrive in
the 2027-28 session; not confirmed on an official NCERT page. Re-check before writing each subject.

**JEE Main 2027 syllabus (official NTA PDF, read 2026-12-15):** Maths 14 units, Physics 20,
Chemistry 20.
- p-Block (groups 13-18, general trends only), Practical Chemistry and Experimental Skills are in it.
- s-Block, hydrogen, metallurgy, solid state, surface chemistry and communication systems are not.
- Linear Inequalities and Linear Programming are not in it. We keep them because NCERT has them.

**JEE Advanced syllabus (official IIT PDF for 2026, read 2026-12-15).** In Advanced but not in JEE Main:
- **Chemistry, as 9 whole chapters** (★, class 11 Ch 10-13 and class 12 Ch 13-17): states of matter, hydrogen, s-block,
  environmental chemistry, solid state, surface chemistry, isolation of metals, polymers, chemistry in everyday life. They have no
  current NCERT chapter, but each has an Exemplar unit in our library. p-Block (class 12 Ch 11) also goes deeper than
  Main: preparation, properties and uses of named compounds. Practical Chemistry adds salt analysis for 12 listed cations.
- **Physics, inside the matching chapter's "Going further (JEE)":** damped and forced oscillations, resonance (Oscillations);
  Doppler effect in sound (Waves); Carnot efficiency (Thermodynamics); Kirchhoff's, Wien's and Stefan's radiation laws
  (Thermal Properties); law of radioactive decay, half-life, mean life (Nuclei); X-rays and Moseley's law (Atoms);
  RC and LR circuits with d.c. (Alternating Current); point masses hitting rigid bodies (Rotation).
- **Maths, the same way:** cube roots of unity, geometry of complex numbers; elementary row and column operations; L'Hospital's
  rule, intermediate value property, Rolle's and Lagrange's theorems; definite integral as a limit of sums; tangents and normals
  to circles and conics, parametric forms, circles through the intersection of two circles; equation of a plane; scalar and
  vector triple products; general solutions of trigonometric equations.

**In Main but not Advanced:** semiconductor electronics.
**Advanced says these are left out, so don't set Level 4 questions on them:** R,S and E,Z naming; benzyne and cine
substitution; stereochemistry of acid-catalysed hydration and elimination; Poiseuille's equation; drug structures.
Label a topic **JEE Advanced** in the notes when Main doesn't need it.

★ marks JEE syllabus topics that are not in the
current NCERT book. These become JEE-only chapters.

### Physics (NCERT Part I + Part II for each class)

**Class 11:** 1 Units and Measurements · 2 Motion in a Straight Line · 3 Motion in a Plane ·
4 Laws of Motion · 5 Work, Energy and Power · 6 System of Particles and Rotational Motion ·
7 Gravitation · 8 Mechanical Properties of Solids · 9 Mechanical Properties of Fluids ·
10 Thermal Properties of Matter · 11 Thermodynamics · 12 Kinetic Theory · 13 Oscillations · 14 Waves
★ Experimental skills (vernier, screw gauge, simple pendulum, error analysis), with the error
analysis part placed next to Ch 1.

**Class 12:** 1 Electric Charges and Fields · 2 Electrostatic Potential and Capacitance ·
3 Current Electricity · 4 Moving Charges and Magnetism · 5 Magnetism and Matter ·
6 Electromagnetic Induction · 7 Alternating Current · 8 Electromagnetic Waves · 9 Ray Optics ·
10 Wave Optics · 11 Dual Nature of Radiation and Matter · 12 Atoms · 13 Nuclei ·
14 Semiconductor Electronics
★ Experimental skills (meter bridge, potentiometer, optics bench, and so on). Logic gates
are in JEE Main 2027; communication systems are not.

### Chemistry (written in three strands: Physical · Inorganic · Organic)

**Class 11:** 1 Some Basic Concepts of Chemistry · 2 Structure of Atom · 3 Classification of
Elements and Periodicity · 4 Chemical Bonding and Molecular Structure · 5 Thermodynamics ·
6 Equilibrium · 7 Redox Reactions · 8 Organic Chemistry: Some Basic Principles and Techniques ·
9 Hydrocarbons
★ States of Matter · Hydrogen · s-Block Elements · Environmental Chemistry (all Advanced only)

**Class 12:** 1 Solutions · 2 Electrochemistry · 3 Chemical Kinetics · 4 The d- and f-Block
Elements · 5 Coordination Compounds · 6 Haloalkanes and Haloarenes · 7 Alcohols, Phenols and
Ethers · 8 Aldehydes, Ketones and Carboxylic Acids · 9 Amines · 10 Biomolecules
★ p-Block Elements (groups 13–18). ★ Principles of Practical Chemistry (salt analysis, titrations,
tests for functional groups). ★ Solid State · Surface Chemistry · Isolation of Metals · Polymers · Chemistry in Everyday Life
(all Advanced only).

### Maths

**Class 11:** 1 Sets · 2 Relations and Functions · 3 Trigonometric Functions · 4 Complex Numbers
and Quadratic Equations · 5 Linear Inequalities · 6 Permutations and Combinations · 7 Binomial
Theorem · 8 Sequences and Series · 9 Straight Lines · 10 Conic Sections · 11 Introduction to
Three-Dimensional Geometry · 12 Limits and Derivatives · 13 Statistics · 14 Probability

**Class 12:** 1 Relations and Functions · 2 Inverse Trigonometric Functions · 3 Matrices ·
4 Determinants · 5 Continuity and Differentiability · 6 Application of Derivatives · 7 Integrals ·
8 Application of Integrals · 9 Differential Equations · 10 Vector Algebra · 11 Three-Dimensional
Geometry · 12 Linear Programming · 13 Probability
★ JEE depth that NCERT leaves out, written as **"Going further (JEE)"** sections inside the right
chapter rather than as separate chapters: quadratic equations in depth (location of roots),
properties of triangles, and so on. Maths changes least between syllabi.

**Size of the job:** 74 NCERT chapters plus 13 JEE-only ones: 87 notes files and 3,480 test questions. A class 11–12
chapter is about 2–3 times the size of a class 7 chapter.

---

## 4. How JEE notes differ from class 5–10 notes

The notes standard does not change. These are additions for JEE:

1. **Derive every formula.** Do not just state it. (This is the "teach why" rule at full
   strength.) In Physics, every result comes from first principles: a free-body diagram, then
   Newton's laws or conservation, then the result. In Maths, every identity and standard integral
   is proved. In Chemistry, every trend is explained from its cause (effective nuclear charge,
   orbital overlap, inductive and resonance effects), not just listed.
2. **NCERT first, then "Going further (JEE)".** Each chapter first teaches the full NCERT content,
   which is the board level. Then a clearly marked section takes the same ideas to JEE depth. A
   student can stop after the first part for board revision.
3. **Problem-solving method, not only content.** Each chapter has a short **"How to attack JEE
   problems on this"** section. It covers which conservation law to try first, when to use
   symmetry, limiting-case checks, dimension checks and elimination tricks for MCQs. Each one comes
   with *why it works*.
4. **Worked JEE-style examples.** Each chapter has at least 3 at Main level and at least 2 at
   Advanced level, all solved step by step with a reason for every step. **Write original
   questions.** Past papers are only for checking the style and difficulty. Do not copy them
   word for word (same copyright rule as the NCERT books).
5. **Exercises:** every NCERT end-of-chapter question is solved behind `[!ANSWER]` (same as now,
   checked by `check_notes.py`). This includes the NCERT exemplar if we add it as a source.
6. **Links between chapters.** JEE problems cross chapters (rotation + energy, electrostatics +
   capacitors + circuits, calculus inside physics). Notes should say where an idea comes back,
   for example "you will use this in Ch 6".
7. **"When it breaks down".** Next to each key formula's *why*, add a `**When it breaks down:**` line saying what it assumes and
   when it stops being true (small angles, ideal gas, constant force, inertial frame, $x \ne 0$), with a quick example.
   Students lose JEE marks by using a right formula in the wrong place.
8. **Start with links back.** The opening lines say which earlier ideas the chapter needs.
9. **Top traps** come from mistakes students really make in JEE: sign conventions, units,
   assuming a "frictionless" surface that the question does not give, wrong options built from
   the most common slip.

### Figures (extending `tools/figures/`)

- **Physics:** extend `geo.py` (or add `phys.py`) with free-body diagrams, inclined planes,
  pulleys, springs, field lines, circuits (resistor, capacitor, battery, inductor symbols), ray
  diagrams and graphs (x–t, v–t, P–V). Every labelled length, angle and value is still asserted
  against the drawn geometry.
- **Chemistry:** structural formulas and reaction mechanisms (curly arrows), orbital diagrams,
  periodic trends, titration curves. Drawn by `org.py`; RDKit only checks the structures (in `tools/verify/`).
- **Maths:** graphs of functions, conics, 3D figures, areas under curves. `geo.py` mostly covers
  these already. Add a plotting helper for curves.

---

## 5. Writing formulas and test questions

**Formulas.** Everything with a power, root, fraction, subscript, Greek letter or chemical formula is typeset.
Never type `x²`, `√2` or `H2SO4` as plain text in class 11–12 files; the checker refuses it.

| Want | Write |
|---|---|
| In a line | `$\sqrt{x^2+1}$` (root over both) or `$\sqrt{x^2}+1$` (root over the first only) |
| On its own line | `$$\int_0^1 x^2\,dx = \frac{1}{3}$$` |
| Chemistry | `$\ce{H2SO4}$`, `$\ce{Cr2O7^2-}$`, `$\ce{N2 + 3H2 <=> 2NH3}$` |
| Units | `$5\ \text{m s}^{-2}$` |
| Vectors | `$\vec{F}$`, `$\hat{i}$` |

- Put one equation per `$$` line. Split one that is wider than the desktop column; the display check lists them.
- A skeleton equation, or an organic one that leaves out by-products, needs `<!-- unbalanced -->` in the same paragraph
  (in a test question, `"ub": true`).
- Figures are SVG and can't use this typesetting: use `<tspan>` with a baseline shift for powers and subscripts.
  Image alt text is plain words.

**Test questions.** Fields on top of the usual `t`, `o`, `n`, `u`, `e`, `k`:

| Need | Write |
|---|---|
| More than one right option | `"o": ["right", "right", "wrong", "wrong"], "m": 2` |
| Rounded decimal answer | `"n": 1.41, "tol": 0.01, "k": "math.sqrt(2)"` |
| Passage shared by 3 questions | `"p": "passage", "pn": 3` on the first of them |
| Figure under the question | `"img": "assets/img/class11/physics/5/name.svg", "alt": "plain words"` |
| Figure under the passage | `"pimg": "…svg", "palt": "plain words"` |
| Match the following | an ordinary one-right-option question over the codes |

Use figures in tests where JEE would: circuits, graphs, free-body diagrams, ray diagrams, structures. Draw them in the chapter's
figure script. The alt text must not give away the answer. Every number answer must have `k`, a formula that recomputes it. Results also show JEE marks: +4 right, −1 wrong, 0 blank;
tick-all questions give +1 per right option if some are missed and −2 if a wrong one is ticked. In JSON, double every
backslash (`"$\\frac{1}{2}$"`).

---

## 6. Writing order and chapter checklist

Each file is one NCERT chapter. The writing order follows topic blocks that run across both
classes. Inside a block, do class 11 before class 12. Subjects run side by side, one block each per round.
Numbers are NCERT chapter numbers; ★ = JEE-only chapter. When a chapter is finished, put ✅ after its number.

| Subject | Block | Class 11 | Class 12 |
|---|---|---|---|
| Maths | Algebra | 1 ✅, 2 ✅, 4 ✅, 5 ✅, 6 ✅, 7 ✅, 8 ✅ | 1 ✅, 3 ✅, 4 ✅, 12 ✅ |
| Maths | Trigonometry | 3 ✅ | 2 ✅ |
| Maths | Coordinate geometry | 9 ✅, 10 ✅ | none |
| Maths | Calculus | 12 ✅ | 5 ✅, 6 ✅, 7 ✅, 8 ✅, 9 ✅ |
| Maths | Vectors and 3D | 11 ✅ | 10, 11 |
| Maths | Statistics and probability | 13, 14 | 13 |
| Physics | Mechanics | 1 ✅, 2 ✅, 3 ✅, 4 ✅, 5 ✅, 6 ✅, 7 ✅, 8 ✅, 9 ✅, ★15 ✅ | none |
| Physics | Heat | 10 ✅, 11 ✅, 12 ✅ | none |
| Physics | Oscillations and waves | 13 ✅, 14 ✅ | none |
| Physics | Electricity and magnetism | none | 1 ✅, 2 ✅, 3 ✅, 4 ✅, 5 ✅, 6 ✅, 7 ✅, 8 |
| Physics | Optics | none | 9, 10 |
| Physics | Modern physics | none | 11, 12, 13, 14, ★15 |
| Chemistry | Physical | 1 ✅, 2 ✅, 5 ✅, 6 ✅, 7 ✅, ★10 ✅ | 1 ✅, 2 ✅, 3 ✅, ★13 ✅, ★14 ✅ |
| Chemistry | Inorganic | 3 ✅, 4 ✅, ★11 ✅, ★12 ✅, ★13 | 4 ✅, 5 ✅, ★11 ✅, ★15 |
| Chemistry | Organic | 8 ✅, 9 ✅ | 6 ✅, 7 ✅, 8, 9, 10, ★12, ★16, ★17 |

### Later — mock papers
- [ ] Mock papers: one full paper for each 10–15 finished chapters, mixed across
  subjects.

### Later — when the new NCERT books arrive
- [ ] Download them, compare their chapter lists with ours, and change the manifests, mappings
  and `notes_coverage.json` counts. Solve any new end-of-chapter questions.

---

## 7. How we make sure it is right

Nothing is ticked until it passes all five layers.

**1. Automatic checks** (`python3 tools/check_notes.py class<N>/<subject>`, `python3 tools/check_tests.py <N>-<subject>`;
Maths tests are just `<N>`). They refuse: maths or formulas typed as plain text, unpaired `$` or brackets, equations that
don't balance, number answers that don't match their formula, unanswered or missing questions, figures that don't match
their script, missing sections. The pre-commit hook runs them again.

**2. Display check.** **Desktop only (user, 2026-12-15): don't check or tune phone layouts.** With the preview server running, open `tools/render-check.html?only=class<N>/<subject>`. It typesets
every formula in notes and tests at desktop width and lists any that fail, mistyped commands, and figures that don't load.
It must show **0 errors**. Then look at the real pages at desktop width (about 1440 px), in light and dark mode.

**3. Answers.**
- Every book question is compared with the book's own answer key. Differences are listed in the Done note and settled by working it again.
- Every numerical answer in notes is recomputed by a script, not by eye. Keep it as `tools/verify/class<N>_<subject>_<ch>.py`
  so it can be re-run. Check derivatives, integrals and identities at several values.
- Check units and limiting cases (what if the angle is 0?), and that a question's given facts can all be true together.
- For each one-right-option question, read every wrong option and make sure it really is wrong.

**4. Diagrams.** Scripts draw from real coordinates and assert what they label: angles, lengths, forces that add up, rays
that obey the lens formula, every atom's valency, number of electrons moved by curly arrows. Then look at every figure in
the browser beside the book's figure: labels readable, nothing overlapping, arrows the right way, right in dark mode.

**5. A fresh pair of eyes.** A separate reviewer that did not write the chapter gets the questions **without the answers**,
solves the Harder and Hardest tests and the JEE section, and compares. It also reads the notes looking for wrong physics,
missing reasons and unclear steps. Every disagreement is worked out, not voted on. The user reads the samples, and
spot-checks one chapter per block.

How to run it: `python3 tools/jee_blind.py class<N>/<subject>/<name> OUTDIR` makes the question paper (options shuffled, answers removed)
and the key. Start one reviewer agent per chapter, at most three at once, and only when the 5-hour limit has plenty left. It first
solves everything and saves its answers to a file; only then does it open the chapter, compare, and read all of it. It edits nothing
and reports problems only, worst first, each with the line and the exact correction. Ask it to check the Done note's "from memory" and
"differs from the key" lists too.

**Problems we didn't foresee.** When any layer, or the user, finds a new kind of mistake: (1) fix it, (2) search every
finished chapter for the same mistake, (3) add an automatic check for it if a script can catch it, (4) write it in *Learnings*.
So each kind of mistake should get through only once.

**Known limits.** Scripts can't judge an explanation or a reaction mechanism, and the equation checker skips equations with
R groups or drawn structures. Those rely on layers 3 to 5.

---

## 8. Decisions (user, 2026-12-15)

1. **Start now.** The class 5–10 rewrite is done.
2. **Mock papers:** yes, but later (stage E).
3. **JEE-only chapters:** yes, add notes + tests for JEE topics that have no NCERT chapter.
4. **RDKit:** yes, install it for drawing molecules.
5. **Depth:** Main and Advanced, both from the start.
6. **Order:** one NCERT chapter at a time, grouped into topic blocks (see §6).
7. **NCERT Exemplar:** use it as an extra source.

---

## 9. Standing brief for a chapter session

The orchestrator's message names your chapters. Everything else is here. Read `CLAUDE.md`, this file (all of it), then the approved
sample for your subject (notes, tests, figure script, verify script). That sample sets the depth, style and layout.

**One chapter at a time.** Finish a chapter completely, with its Done note, before you open the next. If a usage limit stops you, only
one chapter is half done. When you are resumed, look at the files first and carry on from there.

**For each chapter**
1. Read the whole chapter in the book PDF, its exercises and its answer key, and the matching Exemplar unit. The books are only in the
   main checkout: `/Users/ranjeet/Downloads/shambhvi/ncert_books/` (start pages in `INDEX.md`). Render pages that have no text layer.
   Count the exercise questions before you write.
2. Check §3 and both syllabus PDFs (`ncert_books/jee/`) for what Main and Advanced need from this chapter. Label **JEE Advanced**
   only what the Main syllabus doesn't name. Leave out what Advanced excludes.
3. Write the notes: the full board-level chapter, then `## Going further (JEE)`, `## How to attack JEE problems`, exercises, nutshell,
   top traps. Restate Exemplar questions in your own words as practice, without naming the source.
4. Draw the figures with a script, using `geo.py`, `plot.py`, `phys.py` or `org.py`. Don't edit those helpers: put a new shape in your
   chapter's script and say in the Done note that it is worth sharing.
5. Write the 4 x 10 tests. Level 4 is truly Advanced: two or more ideas, with some tick-all, a passage and figures where JEE would.
6. Write the verify script. It recomputes every number in notes and tests. Plant a few wrong answers to prove it catches them.
7. Run `tools/jee_add.py`, then `check_notes.py`, `check_tests.py`, the verify script and
   `tools/render-check.html?only=class<N>/<subject>`. All must show 0 problems.
8. Look at every figure, and read the real pages at 1440 px in light and dark. **Desktop only: never check or tune phone layouts.**
9. Write the Done note, with the ideas each Level 4 question joins, `tmp/jee-progress/<class>_<subject>_<ch>.md`.

**What the blind reviewers found in the samples. Check for these yourself before you finish.**
- A side remark or "for example" that is false. Work every example, even the ones in passing.
- A result proved for a special case, then used in general. Extend the proof or say the limit.
- "It can be shown", "clearly", or a result in a figure with no reason given.
- A question with a missing condition (sign of a constant, acute or obtuse, free to move, dilute or concentrated), or with two right answers.
- One letter with two meanings in a section. Use `c_0`, `m_{\text{red}}` and so on.
- Two places in the chapter that disagree with each other.
- A fact from memory. Give its source in the Done note, or leave it out.
- **A Level 4 question that is really Level 2 or 3. Found in every round 1 chapter.** For each Level 4 question write down the two or more ideas it joins. If
  it is a worked example with new numbers, or one formula used once, replace it.
- A new test question with the same numbers as a worked example, in this chapter or another one of the subject.
- A rule given without its condition: "only expansion work", "if they are getting nearer", "both coefficients rational".
- Practice questions that repeat an exercise or a worked example.
- **A past paper or coaching question with new numbers.** Search the web for every Level 4 question and every JEE worked example before you keep it.
- Figures not to scale, or a label that says another number than the one drawn. Print the computed value.

**Rules.** Never commit or push. Never edit this file, `PLAN.md`, `CLAUDE.md`, the manifests or coverage file by hand, `assets/js`,
`assets/css`, the shared helpers or checkers, or another chapter's files. Don't start other sessions or agents. Use the preview server
already running on port 8000 and leave it running. Never call
`localStorage.clear()` there: it wipes the user's saved answers and ticks. Anything you can't settle goes under "Unsure" in the Done note.

---

## Learnings

- 2026-12-15: chapter start pages for every book are in `ncert_books/INDEX.md`.
- Some pages have little or no extractable text (e.g. class 11 Gravitation, Chemistry Units 8-9).
  Render those pages with `pdftoppm` and read them as images.
- Exemplar unit numbers follow the older, longer textbooks. Match units to chapters by title.
- 2026-12-15: KaTeX 0.16.11 with mhchem is kept in `assets/vendor/katex/` (about 630 KB, woff2 fonts only), so formulas don't
  depend on another website. Loaded only on class 11–12 pages and their tests.
- KaTeX prints an unknown command in red without raising an error; `render-check.html` looks for that colour.
- Formulas are typeset when a chapter is opened, so a page with 15 long chapters still loads fast.
- 2026-12-15: a formula inside a table made the whole phone page scroll sideways (found by the Physics sample). Fixed in
  `style.css`; `render-check.html` now reports "page too wide" for anything that sticks out. Class 11–12 table cells now wrap.
- 2026-12-15: `math.js` keeps a full stop, comma or bracket that touches a formula on the same line as it. Nothing to do when writing.
- In bold answers write variables with `$\boldsymbol{mgL}$`; `\mathbf` prints them upright, like vectors. Keep `\mathbf` for numbers with units.
- Messages to a child session wait until its current turn ends, so put every rule in the brief at the start (e.g. desktop only).
- A blind review finds what scripts can't: wrong syllabus labels, a false side remark, missing conditions, reasons left out. Keep one per chapter.
- Test options are shuffled, so explanations must name the option's content, never "the first" or "the last", and figure labels use P, Q, R, S.
- Remarks about an answer stay inside its `[!ANSWER]` block (`check_notes.py` now catches strays on class 11-12 pages).
- Archive finished child sessions as soon as their chapters are committed (Remote Control off first), even while other sessions
  share the folder: tried 2026-12-15, and the shared folder stays. While sessions are writing, commit only the finished chapters' files.
- The user wants the work to restart by itself after each 5-hour limit resets (2026-12-15). The orchestrator schedules a one-shot restart
  at the start of each run, for just after the next reset. **Switched off on 2026-12-16**: the user wants some weekly usage kept in store, so nothing restarts until they ask. It still never commits without approval.
- `check_tests.py` now refuses explanations that point at an option by its place ("the last one is false").
- 2026-12-16: class 11 Maths Ch 2 points ahead to class 12 Maths Ch 1 for one-one, onto, composition, inverse and equivalence relations. That
  chapter must teach them, and also how to count one-one functions, onto functions and equivalence relations.
- Every replaced question is solved again by the orchestrator before a round counts as finished (round 1: 36 of 36 right).
- A reviewer agent can stop at a permission prompt (moving a file in `/tmp`). Tell reviewers to write only in their own folder and not to move files.
- Round 2 reviews, mistakes to look for: a rule without its limits (rolling on a moving surface, Le Chatelier at constant pressure, "a free element
  can't stay at 0"); ranked rules that clash with one that must always hold; alt texts that name an arrow the figure lacks; a direction slip
  (acid "raises" pH); one letter with two meanings; a book value that our own worked example contradicts (lime water).
- Easier than the rest of Level 4, worth replacing some day: Maths 7 Q6, Chemistry 7 Q5 and Q10.
- Unused figures to delete with their drawing lines: `class11/physics/2/test_vx.svg`, `class11/math/5/test_fg.svg`.
- 2026-12-22, last two reviews of round 2. Mistakes to look for: a right result with a false reason ("V is large, so b can be dropped": both corrections shrink
  alike); an everyday example that has another cause (air currents, not diffusion, carry a smell); "the energy would become positive" when a conserved quantity
  forbids it (slowly falling G); a statement for circles used for every orbit; energy and force mixed up (1/r⁶ is the energy).
- `render-check.html` "page too wide" used to name a clipped root sign instead of the culprit. Fixed: it now skips svg and MathML. A long inline formula after a
  long sentence is the usual cause; split the sentence.
- Differs from the book, Physics 7: with slowly falling G the Earth's orbit grows but the Earth never leaves (the Exemplar key says that it does).
- 2026-12-22, round 3. All 360 test answers matched, and every replaced question was solved again by the orchestrator. The reviews mostly found past paper
  questions with new numbers in Level 4, missing conditions (black walls, uniform bar, Kirchhoff's law), false reasons for true facts (ice under a thread, "ΔH and
  Ea are not connected") and a figure label that didn't match its line.
- A reviewer can misread the syllabus: one said that JEE Main doesn't name inverse functions; Unit 7 does. Search the whole of both PDFs before a label changes.
- A child session ran `localStorage.clear()` on port 8000 and may have wiped saved answers. §9 now forbids it.
- Values where our notes differ from the book: water's thermal conductivity is 0.6 W/(m K) (book 0.8), lead's expansion coefficient is 2.9 × 10⁻⁵ K⁻¹ (book 0.29);
  Chemistry 3 exercise 3, the unit of a zero order k is mol L⁻¹ s⁻¹; Exemplar 14, k doesn't change with concentration.
- 2026-12-22, round 4. All 360 test answers matched, and every changed test question was solved again by the orchestrator. Mistakes to look for:
  a trend stated for all periods that holds only in some (group 15 to 16, electron gain down a group); a test for the best case that the worst case passes too (corner of a
  region); "bounded" or another condition missing (value of a slope over a region, elastic bounce, dialysis); a "complete" list of cases that isn't (three planes with |A| = 0);
  a rule proved only for order 2 and 3; a right fact with a wrong reason (heat capacity of water vapour, thallium, "the bob is at large angles only for a moment");
  a quantity in a question described loosely, so that the literal reading gives another number; worked examples that are past JEE questions.
- `check_tests.py` now also refuses "the last system", "the last graph" and so on in explanations of option questions, because the options are shuffled.
- A reviewer made an empty folder beside the figures, and `check_notes.py` then reported a problem. Tell reviewers to create nothing there.
- Soft warnings that are fine: Chemistry 3 (class 11), ★13 and ★14, "answers with steps or lists". Many of their exercises are one-line choices.
- Small fix for later: class 11 Chemistry Ch 2 gives "symmetry" as a reason for the stability of half-filled subshells; Ch 3 says that it is only a name.
- Bond lengths Br-Br 228 pm and C-Br 194 pm in class 11 Chemistry Ch 3 have no source yet; the notes say "about".
- Round 4, answers that differ from a book key are listed with reasons in each Done note. Examples: refrigerator 4.5 kJ/s (book 19); Exemplar Linear Programming 16, 17, 22, 31;
  Exemplar Oscillations: hand taken away 3.5 Hz (key 2.8), platform 885 N lowest and 95 N highest (key reversed), V-tube with sin 45°.
- 2026-12-23, round 5. All 360 test answers matched, and every changed test question was solved again by the orchestrator. Mistakes to look for:
  an **operator that loses answers** (taking the tangent of both sides loses angles of 90°); an estimate that can't tell two roots apart near the end of a range; "whole-number coordinates" when
  negative ones count (write "integer"); a condition that four points on one line also pass; four equal sides in space without "flat"; "equal intercepts" when the line through the origin fits too;
  one sentence that says a d electron shields badly and another that says it shields well; a "high" value that the chapter's own table shows as low (copper); the visible band taken for the splitting
  when the ion has several d electrons; a right result for equal masses whose reason fails for unequal ones; a test for the answer that the right answer fails (field near a shell).
- Figures of instruments: check how the thing works, not only whether it looks right. The small jaws of the vernier were drawn the wrong way round, and a force arrow was hidden behind a ball.
- Level 4 and Level 3 still attract known questions with new numbers: round 5 replaced about 15. Search the distinctive questions of Level 2 and 3 too, not only Level 4.
  Compare every test question with the Exemplar unit as well: two were Exemplar questions turned round or with new numbers, and no script or reviewer noticed.
- Left for class 12 Physics ★15: Main experiments 10 to 18, and for Advanced the u-v method, Ohm's law, meter bridge and post office box.
- Round 5, answers that differ from a book key are listed with reasons in each Done note. Examples: Physics 1 (class 12) exercises 1.17 and 1.18 have their keys swapped, 1.22 is 0.1 µC/m
  (key 10), 1.23 is 1.9 × 10⁻¹⁰ N/C (key 1.9); Chemistry 4 (class 12) densities of Sc and Ti and the melting point of samarium; Chemistry 5, in-text 5.3 has no geometrical isomers;
  Maths 11, equal opposite sides don't prove a parallelogram in space.
- 2026-12-23, round 6. All 360 test keys were right, and every changed test question was solved again by the orchestrator. Mistakes to look for:
  "changes little" used for "falls more slowly" (lattice enthalpies of the sulphates, against the chapter's own example); "more than makes up for them" when the numbers say no; a statement about a part told of the whole (the
  electrons are paramagnetic, the solution isn't); a rule for an **inflexion** or for the **range** without its conditions (tangent, finitely many critical points); "fails where the bottom is 0" when it only may fail; a statement
  that can be defended because the event never happens ("needs more than 0.4 mol" for a solid that never dissolves); a battery whose internal resistance isn't named; "silicon" for "pure silicon"; a current that "empties"
  a row of cells which it charges; two scales of electronegativity in one book; a compound put in the wrong class (S₂Cl₂ is a monohalide); g used in the answer but not given in the question.
- A named syllabus item can be missing although the chapter says "covers both": tick each named reaction and use in the syllabus PDF, not only the headings.
- Explanations must not number shuffled statements either ("<b>1:</b> …"). `check_tests.py` refuses this now.
- Figures: a wire was drawn straight through a galvanometer, and neither the script nor the first look at the contact sheet found it. Look at circuits in large size.
- Search the **function or the setting**, not only the numbers. Round 6 found copies of JEE Advanced 2020 (functional equation), coaching sites, the Exemplar and Irodov (electromagnetic pump) that way.
- JEE Advanced 2027: the syllabus was not on jeeadv.ac.in on 2026-12-23 (IIT Delhi organises; exam on 23 May 2027). Round 6 used the 2026 one. Neither syllabus names the potentiometer or the cyclotron; Main names the metre bridge.
- Soft warnings that are fine: ★11, ★12 (class 11) and ★11 (class 12) Chemistry, "answers with steps or lists" and callouts. Many of their exercises are one-line choices.
- Interhalogens: ClF at about 473 K, ClF₃ at about 573 K (school source, brainkart.com, page read; not in our NCERT PDFs); a value "from memory" (437 K) was found nowhere. Never join two sources into one range.
- `tools/verify/_t.py`: an empty stray file of a writer. It isn't committed.
- Round 6, answers that differ from a book key are listed with reasons in each Done note. Examples: Maths 6 (class 12) exercise 6.2 Q14 a ≥ −2 (key a > −2) and Miscellaneous Q4 without 0; Physics 2 exercise 2.9 106 pF and Exemplar 2.27
  (factor ½); Physics 4 Exemplar 4.23 100 g (key 1 g) and 4.27 (d); Ohm's book is from 1827 (book 1828); Chemistry ★11 (class 11) Exemplar 73, 340 g of H₂O₂ (key 68 g); Chemistry ★11 (class 12) exercise 53, 12 single bonds (key 9).
- 2026-12-24, round 7. All nine chapters blind-reviewed, and every replaced test question solved again by the orchestrator. Mistakes to look for:
  a rule from one example told as general: "the force always brakes" (only in a steady field), "–OH on C2" for the iodoform test (1-phenylethanol has it on C1), "a ring keeps its oxygen" (only a benzene ring),
  "twice the area" for a function and its inverse (only if both ends lie on y = x); a list "the earlier line wins" that the chapter's own data break: test it against them; cold doesn't line up magnetic domains;
  solutions lost by dividing that one place names and another doesn't; the interval of a formula taken for the interval of the solution.
- A tolerance must reject the wrong value that the explanation names, and the likeliest slip as well (1.37 against 1.35).
- Old JEE questions with new numbers still count as copies: round 7 found one from JEE Advanced 2018 at Level 3.
- Chemistry typesetting: `\ce{X-}` prints a minus **charge**, so write an open bond as `\bond{-}`; a full stop in an arrow label prints a raised dot. `***a* and *b***` prints stray stars.
- Chemistry figures: an atom that shows one lone pair must show all of them. Seven figures of class 12 Ch 6 (a sample chapter, already live) were corrected for this.
- Figures: a current on the rim of a drawn cylinder belongs on the near half; field lines don't end at a superconductor; eddy-current loops must cross the edge of the field; a resonance curve must come from one real formula
  (ω₁ω₂ = ω₀²); no label where a curve crosses it.
- Free LC oscillations are named only by Advanced, parallel a.c. circuits by neither syllabus; the notes of Physics 7 (class 12) say so, and a few test questions use them.
- Reviewers must keep every output inside their own folder; say so in the prompt.
- Round 7, answers that differ from a book key are listed with reasons in each Done note. Examples: Maths 7 exercise 7.9 Q9 is 6, option (A) (key D, 4), and 7.10 Q20 has strictly no value; Maths 8 Exemplar 23 is 16 (key 15);
  Maths 9 Exemplar 36 degree 4, 42 degree 3, 45 none; Physics 5 Exemplar 5.25 a = 3R/2 for a wire frame; Physics 7 Exemplar on power leaves out cos φ; Chemistry 7 the names in 7.3(i), 7.23(ii) and 7.23(v);
  Chemistry 9 (class 11) 9.7 is 3-ethylhex-3-ene (key 4-ethylhex-3-ene).
