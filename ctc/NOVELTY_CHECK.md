# Novelty check: no-signalling tests, the κ–β model and past-preserving selection

First round 2026-11-22; second round the same day; third round 2026-11-24 (past-preserving selection vs. Hartle 1994); fourth and fifth rounds 2026-11-25; sixth round 2026-11-26 (forward citations). Written with AI assistance (Claude). Scope is limited: a few rounds of web search, with five papers read in the original (Bub–Stairs in full; Araújo–Guérin–Baumeler Sections I–III; most of Allen 2014; Silva et al. 2017 in full; Hartle 1994, see the third round). Other judgments rest on abstracts. No expert has confirmed any of this, so "not found" does not mean "nobody has done it".

## Summary

| Result of this project | In the literature? | Judgment |
|---|---|---|
| P-CTC lets Alice signal faster than light to a Bob who shares entanglement | **Yes.** Bub & Stairs 2014, Section III, argue explicitly that P-CTCs allow superluminal signalling | not new |
| Whether D-CTC signals depends on how the rule is applied (reduced state vs. branch by branch) | **Largely yes.** Cavalcanti–Menicucci–Pienaar 2012 (the preparation problem) and Bennett et al. 2009 (the linearity trap) show that D-CTC's predictions depend on how a mixed input is decomposed. Bub & Stairs 2014, Section II, discuss a related issue in different terms: D-CTC's outcome depends on the reference frame in which the state is regarded as entangled. None of them states the "reduced state vs. branch by branch" contrast exactly as here | not new in substance |
| P-CTC does not signal ⇔ C†C ∝ 𝟙 | **In substance.** Araújo–Guérin–Baumeler 2017, Section III: the P-CTC map is linear if and only if the postselection probability is constant for all local operations and inputs, which is exactly the process-matrix case. They prove the linearity condition but do not discuss signalling; the C†C form is not stated but is the direct single-party consequence | very little new |
| Classical κ–β two-parameter model (P-CTC and D-CTC as corners) | No continuous family interpolating the two was found. **Closest prior work: Allen 2014**, who writes T-CTC as a weighted mixture of P-CTC and an ordinary quantum channel (Eq. 33) and says transition-probability theories form a class with no unique integration measure. He gives one point, not a continuous family, and does not connect it to D-CTC (second round, original read) | possibly new, but less new than first estimated; any paper must cite Allen 2014 and explain the difference |
| In the κ–β family, "reweighting" and "signalling" are the same thing (Proposition 1) | No explicit statement found. Implicit in spirit in the Baumeler–Wolf definition of classical process functions (a unique, normalized consistent solution for every local operation, i.e. no reweighting allowed) | low to moderate novelty |
| Past-preserving selection (PPS) | **Partly.** The rule inside each recorded world is Hartle 1994, Eq. (5.6). Hartle's framework reweights the recorded past; PPS does not, and Hartle does not propose that version (third round) | the within-world rule is known; only the "do not reweight the recorded past" modification may be new. Sixth round: not found among the papers citing Hartle 1994; the closest prior works are Anderson 1995 (a causal fix that drops the selection) and Kent 2002 (nonlinearity conditioned on past-light-cone outcomes cannot signal). **Ninth round: Devin 2014's "insulation rule" already fixes the weights of sub-ensembles and renormalizes only inside them**, as an ad hoc rule, with sub-ensembles defined by whether a time machine acts, not by all records outside J⁺; it still lets the loop reweight recorded bits inside the sub-ensemble. PPS refines the partition and proves the theorems |

**Overall:** the core no-signalling conclusions (reweighting implies signalling; P-CTC signals; D-CTC's signalling depends on interpretation) are known. This project reproduces them independently. What may be new is the κ–β interpolation with its signalling map, and the causal modification of Hartle's rule (PPS) with the theorems H1′–H3′.

## What this means for the project

1. **Good news:** the code independently reaches conclusions consistent with Bub–Stairs and Araújo et al., which is external support for its correctness.
2. **Bad news:** "H2 and no-signalling exclude each other" cannot be the main contribution of a research note; it is already known that nonlinear P-CTC signals and that its linear version (the process matrix) does not reweight.
3. **Araújo et al. clarify H2's position:** non-signalling P-CTC is exactly the process matrix. So the route "keep consistency, give up reweighting" already has a complete framework in the literature (phase 2's process matrices). If H2 is rewritten, the question is: what observable future effect can a loop still leave in the process-matrix framework?

## Sources read

- J. Bub, A. Stairs, "Quantum Interactions with Closed Timelike Curves and Superluminal Signaling", [arXiv:1309.4751](https://arxiv.org/abs/1309.4751) (full text). Their signalling conclusion rests on a consistency condition they propose; Bennett et al. disagree.
- M. Araújo, P. A. Guérin, Ä. Baumeler, "Quantum computation with indefinite causal structures", Phys. Rev. A 96, 052315 (2017), [arXiv:1706.09854](https://arxiv.org/abs/1706.09854) (Sections I–III in the original; Section VI onward not read). Sections I–III do not mention signalling.
- E. Cavalcanti, N. Menicucci, J. Pienaar, "The preparation problem in nonlinear extensions of quantum theory", [arXiv:1206.2725](https://arxiv.org/abs/1206.2725) (abstract only).
- J.-M. A. Allen, "Treating Time Travel Quantum Mechanically", Phys. Rev. A 90, 042107 (2014), [arXiv:1401.4933](https://arxiv.org/abs/1401.4933) (original read up to Section V; only the last ~19,000 characters not read).
- R. Silva et al., "Connecting processes with indefinite causal order and multi-time quantum states", New J. Phys. 19, 103022 (2017), [arXiv:1701.08638](https://arxiv.org/abs/1701.08638) (full text).
- J. B. Hartle, "Unitarity and causality in generalized quantum mechanics for nonchronal spacetimes", Phys. Rev. D 49, 6543 (1994), [arXiv:gr-qc/9309012](https://arxiv.org/abs/gr-qc/9309012) (full text; see the third round).
- T. C. Ralph, "Problems with modelling closed timelike curves as post-selected teleportation", [arXiv:1107.4675](https://arxiv.org/abs/1107.4675); S. Ghosh et al., "Quantum Signaling to the Past Using P-CTCs", [arXiv:1708.03521](https://arxiv.org/abs/1708.03521) (search snippets only; both concern signalling to the past, not spacelike signalling).
- The Baumeler–Wolf papers on classical process functions, and [arXiv:2512.23599](https://arxiv.org/abs/2512.23599) (search snippets only).

## Second round (same day)

**Allen 2014, Section IV C to most of Section V read in the original:**

- Definition of T-CTC (Eqs. 24–26): a Haar integral over all pure loop states. The closed form (Eq. 33) is a P-CTC term plus d times the "fully random loop" channel. Allen notes that T-CTC is a weighted mixture of P-CTC and an ordinary channel, which makes it tempting to see it as "noisy P-CTC".
- Transition-probability theories are "a class of theories", because the integration measure has no unique natural choice (§IV E.6).
- "Weighted D-CTC" (§IV C): when D-CTC has several fixed points, give each a weight. This is a selection rule inside D-CTC, not an interpolation towards P-CTC.
- Signalling: §IV E.5 says T-CTC's nonlinearity makes an "entanglement detector" possible, as for D-CTC and P-CTC.
- This project implements T-CTC as a fourth rule and reproduces Eqs. 33, 35, 38 and 40; see [T_CTC.md](T_CTC.md).

**Silva et al. 2017 (full text):** process matrices correspond to a class of "linear" two-time states, for which normalization holds automatically for every local operation, with no measurement-dependent renormalization (Eqs. 19, 21, 29). This is the same as the linearity condition of Araújo et al., but the paper does not discuss CTCs or signalling.

**Search for interpolating families:** several rounds of searches with different keywords found no continuous family interpolating D-CTC and P-CTC. Results were single models, D-CTC plus decoherence (used to select a unique fixed point), or generalizations of P-CTC.

**Updated judgment:** the κ–β model may still be new, but Allen 2014 already took the step "P-CTC mixed with a non-selecting channel", so it is less new than first estimated. The real differences: κ–β is a continuous two-parameter family, its other corner is D-CTC, and it comes with a full signalling map.

## Third round (2026-11-24): past-preserving selection vs. Hartle 1994

**Source:** J. B. Hartle, Phys. Rev. D 49, 6543 (1994), [arXiv:gr-qc/9309012](https://arxiv.org/abs/gr-qc/9309012). **Read in full** (arXiv v1 PDF converted to text, 41 pages, Sections I–VIII and appendix; some formula symbols were damaged in the conversion, and the formulas below were reconstructed from context). Equation numbers follow the PDF's section numbering; the arXiv HTML rendering numbers equations sequentially (for example Eq. (5.5)–(5.6) appear there as (39)–(40)). A second, independent reading on 2026-11-24 confirmed Sections I–III verbatim and Section V at summary level.

### What Hartle does

In a fixed background spacetime with a nonchronal region NC, he uses generalized quantum mechanics (decoherence functionals) to treat a non-unitary evolution X through NC. The central formula is Eq. (3.12):

    D(β′, α′; β, α) = Tr(C_β′ X C_α′ ρ C_α† X† C_β†) / Tr(XρX†)

C_α is a chain of projections before NC, C_β a chain after NC. Whole histories are normalized by one constant, Tr(XρX†).

### Point-by-point comparison

| Item | Hartle 1994 | Past-preserving selection (PPS) |
|---|---|---|
| State after NC | ρ̄ = XρX† / Tr(XρX†) (Eq. 6.7), the P-CTC formula (X corresponds to C). Hartle does not regard it as a state on a spacelike surface | each world k separately: C\|k⟩/‖C\|k⟩‖ |
| Probabilities before NC | p(α) = N·Tr(X C_α ρ C_α† X†) (Eq. 4.1), **changed by the future NC**. Hartle calls this acausal and says comparing (4.1) with (4.2) experimentally could detect a future NC | p(k) = ⟨k\|ρ\|k⟩, **unchanged** |
| Conditional probability given a recorded initial state | §V measurement model: when the initial alternatives α are decohered by a persistent record of an apparatus (Eq. 5.4), p(β\|α) = \|⟨β\|X\|α⟩\|² / Σ_β′ \|⟨β′\|X\|α⟩\|² (Eq. 5.6) | identical (X corresponds to C) |
| Joint probability given a recorded initial state | p(β, α) = N·\|⟨β\|X\|α⟩\|²·⟨α\|ρ\|α⟩ (Eq. 5.5), so p(α) ∝ ⟨α\|ρ\|α⟩·‖X\|α⟩‖², the P-CTC reweighting | p(α) = ⟨α\|ρ\|α⟩ |
| World with no consistent history (X\|α⟩ = 0) | not discussed; (5.6) is 0/0 | falls back to the open loop, the limit of a slightly noisy loop (Theorem 8; first D-CTC) |
| Is there a "state"? | explicitly no: no ρ_eff can be defined on a spacelike surface (Section IV) | yes: PPS is an ordinary quantum channel |
| No superluminal signalling | proved in Section VII, assuming the two regions are **initially uncorrelated** and that **their common future contains no NC** (Eqs. 7.6–7.7). Hartle remarks that correlations produced by an NC in the common future deserve study | holds for every shared state (Theorem 0, fixed record basis) |
| Does it propose a version that does not reweight the past? | **No.** Reweighting is treated as a feature of the theory, not a defect to remove | this is the definition of PPS |

### Conclusions

1. **The within-world rule of PPS is not new.** It is Hartle 1994, Eq. (5.6): the conditional probability when the initial state is decohered by a persistent record. It also equals P-CTC acting on a definite input (see [PERSPECTIVES.md](../PERSPECTIVES.md), 1.5).
2. **PPS differs from Hartle in exactly one place, by a deliberately opposite choice:** the probabilities of the recorded past. In Hartle's framework they are reweighted by ‖X\|α⟩‖² (which he calls acausal); PPS keeps them fixed. In Hartle's terms, PPS keeps the conditional probabilities of Eq. (5.6) but replaces the world weights in the joint probability by the causal version of Eq. (4.2).
3. **This causal version does not appear in Hartle 1994.** That is one paper. Later work citing Hartle 1994 has not been checked, and the structure "each recorded world normalized separately" may appear in the decoherent-histories literature.
4. **Relation to this project's no-signalling results.** Hartle's no-signalling proof excludes initial entanglement. The P-CTC signalling examples in [NO_SIGNALLING.md](NO_SIGNALLING.md) use initial entanglement, so there is no contradiction: the project's results fall into the case Hartle explicitly excludes and calls worth studying.
5. **A hint for the record-basis problem.** In Hartle's framework only **decoherent** past alternatives can be assigned probabilities, and when X is non-unitary, which alternatives decohere can itself depend on the future NC (Eq. 4.7). He also notes that real decoherence mechanisms are local in time and largely unaffected by a future NC. This gives PPS a candidate record basis with support in the literature: **the past alternatives decohered by local environmental mechanisms**, in line with the suggestion in PERSPECTIVES.md 3.1 that the basis should be fixed by the interaction, not the state.

**Updated judgment:** PPS cannot be claimed as a new rule as a whole. What may be new reduces to one sentence: in a Hartle-type generalized quantum mechanics, fix the probabilities of recorded past alternatives at their causal values and apply Hartle/P-CTC conditioning only inside each record; the result is a non-signalling quantum channel for which H1′–H3′ hold. Any research note using PPS **must cite Hartle 1994, Eqs. (5.5)–(5.6), and present PPS as a causal modification of Hartle's framework**, not as a new rule.

## Fourth round (2026-11-25): Gell-Mann–Hartle generalized records

Read in full: M. Gell-Mann, J. Hartle, "Alternative decohering histories in quantum mechanics", [arXiv:1905.05859](https://arxiv.org/abs/1905.05859) (a 1990 conference paper posted in 2019).

- **Strong decoherence** (C_α ρ = R_α ρ, with orthogonal "generalized records" R_α) is the same structure as Theorem 4's record sectors. A perfect readout gives it for every input state (tested).
- **Their records are not restricted in time** (any later T), and they set wormholes aside. The restriction to records outside the loop's causal future (Theorem 5) is not in their paper; it is needed only when a loop is present.
- **They say singling out a set needs the Hamiltonian**, but give no rule. Theorem 4's pointer basis is one concrete answer for readouts. It is close to Zurek's einselection, so it is not new as an idea.
- **Judgment:** the record structure is known (Gell-Mann–Hartle, Zurek). What may be new is only its combination with a loop: the causal restriction, and Hartle 1994's within-world rule applied to the resulting worlds.
- A statement attributed to these authors in an earlier search summary, that "persistence of the past is not guaranteed by quantum mechanics alone", was not found in arXiv:1905.05859, 0806.3776 or quant-ph/0609190. It is not used.

## Fifth round (2026-11-25): PPS and process matrices

- Araújo–Guérin–Baumeler 2017 (Sections I–III read earlier): a P-CTC is a process matrix exactly when it is linear in the parties' operations.
- Checked here (`ctc/tests/test_operation_linearity.py`): PPS is linear in a mixture of loop operations if the mixing coin is recorded outside the loop's causal future, and not linear if it is unrecorded. So PPS is not a process matrix.
- No search was made for earlier work on loop rules that are linear in states but not in operations. "Possibly new" here means only "not looked for".

## Sixth round (2026-11-26): forward citations of Hartle 1994, Lloyd 2011 and Allen 2014

**Method.**

- Every paper citing Hartle 1994 (gr-qc/9309012) was listed from INSPIRE (78 records) and Semantic Scholar (59; 26 not in INSPIRE), 100 unique entries in all.
- All 100 titles and abstracts were read and screened by hand for a rule that keeps recorded past probabilities, conditions the loop on records or on a causal region, or modifies Hartle's rule to make it causal.
- Papers citing Lloyd et al. 2011 (both papers, 169 + 116 citations) and Allen 2014 (27) were listed from INSPIRE: 209 unique papers. They were screened by keywords (record, decoherence, past, light cone, worlds, relativistic causality); the 32 matches were read at abstract level.
- Seven papers were read in full (text extracted from the PDFs): Kent 2002, Rosenberg 1997, Anderson 1995, Hartle 1997, Lee 2011, Paganini 2020 and Shepelin et al. 2021. Bishop–Costa–Ralph 2024 was read in part.

**Findings, closest first.**

| Paper | What it does | Relation to PPS |
|---|---|---|
| **A. Anderson, "Unitarity restoration in the presence of closed timelike curves", PRD 51, 5707 (1995), gr-qc/9405058** [full] | Notes that Hartle's prescription (and Friedman–Papastamatiou–Simon) is acausal: CTCs in the future change present probabilities. Proposes replacing the nonunitary evolution X through the CTC region by the unitary factor U_X of its polar decomposition X = R U_X. The result is causal, linear in the initial state and probability-preserving; CTCs no longer affect earlier predictions. Only invertible X | **The earliest causal modification of Hartle's framework.** It reaches causality by dropping the nonunitary factor R, which carries the consistency weighting, so the loop has no selection effect at all (H2′ fails), and it is undefined for paradoxes (non-invertible X). PPS keeps the weighting inside each recorded world. Any write-up must cite Anderson 1995 as prior work on a causal fix of Hartle's rule |
| **S. Rosenberg, "Testing causality violation on spacetimes with closed timelike curves", hep-th/9707103 (1997)** [full] | Computes in Hartle's framework, p(α) = Tr[X P ρ P X†]/Tr[X ρ X†], how a later CTC region changes a scattering cross-section measured before it. No fix proposed | The acausality PPS removes, worked out quantitatively. Supports the motivation for PPS |
| **A. Kent, "Nonlinearity without superluminality", quant-ph/0204106 (2002)** [full] | Defines a particle's *local state*: the joint state conditioned only on measurement outcomes in its past light cone, then reduced. Any nonlinear evolution that depends only on the local state cannot signal, because a light-speed network of computers could emulate it inside standard quantum theory. No time travel | **The same structural idea:** a nonlinear rule cannot signal if what it depends on is fixed by recorded outcomes in a causal region. Theorem 5's proof (PPS as a channel on the inputs, given the records outside J⁺(M)) is the loop analogue of Kent's emulation argument. **Difference:** Kent conditions on the past light cone; PPS must condition on everything outside J⁺(M), spacelike records included. Our light-cone tests show that conditioning on the causal past alone lets the loop change a spacelike record (1/3 instead of 0.5), because postselection renormalizes globally, which Kent's local dynamics never does. Kent cites Hartle 1994 only as "a class of alternatives". Should be cited |
| **Shepelin, Rostom, Tomilin, Il'ichov, "Multiworld motives by closed time-like curves", J. Phys. Conf. Ser. 2081, 012029 (2021)** [full] | "S-CTC": same output as P-CTC without measurements; for a measurement *inside* the loop interval it introduces worlds W± with recorded outcomes, two ways of connecting them through the loop, and averages the two with weight 1/2. Each connection alone lets Alice signal to Bob; only the average does not | Shares the idea that worlds of recorded outcomes are a technical necessity, but splits on outcomes inside the loop region, not on records of the inputs outside J⁺(M); no-signalling comes from averaging two topologies, not from keeping recorded probabilities fixed. Not PPS |
| J. B. Hartle, "Quantum pasts and the utility of history", gr-qc/9712001 (1997) [full] | A quantum past is not necessarily permanent (later data can destroy decoherence); strong decoherence makes it permanent. No CTCs | Background for Theorem 4's records (strong decoherence), as in the fourth round |
| H. K. Lee, "A finite state model for time travel", arXiv:1101.1927 (2011) [full] | Classical Markov chain with a loop; paradoxes excluded by probability axioms; the loop *may* change past probability distributions when no contradiction arises | Opposite to PPS on the key point; a classical model to compare with κ–β |
| C. F. Paganini, "No events on closed causal curves", arXiv:2005.05748 (2020) [full] | In the ETH approach, under a conjecture, points on closed causal curves are indistinguishable, so such curves have no physical significance | Different framework; no selection rule |
| Bishop, Costa, Ralph, arXiv:2407.14577 (2024) [part] | Weak-measurement tomography assigns an operational state to the system on the loop under D-CTCs and P-CTCs | Weak measurements are used because strong ones disturb consistency; consistent with treating weak records separately (Theorem 4c); no rule |

Also screened, not related to PPS: Kalyana Rama–Sen 1994 (paradox without classical solution), Cassidy 1994 and Hawking 1995 (non-unitarity, loss of coherence), Everett 2004 (path integrals and many worlds), Brun–Wilde 2010 (P-CTC acausality, known), Vilasini–Colbeck 2022 (causal loops without superluminal signalling in Minkowski space, a framework result), Kopel 2026 (records in discarded registers make a loop channel entanglement breaking), Ji–Lloyd–Wilde 2025 (retrocausal capacity of P-CTCs).

**Judgment.**

- No paper found proposes PPS: postselection inside worlds defined by records outside the loop's causal future, with recorded probabilities unchanged.
- The novelty claim must be narrowed and placed:
  - Anderson 1995 already made Hartle's rule causal, by removing the selection.
  - Kent 2002 already showed that nonlinearity conditioned on causally recorded outcomes cannot signal.
  - PPS is a third option between them: keep the selection, condition it on records, and take the conditioning region to be the complement of J⁺(M), which postselection requires, rather than the past light cone.
- Limits of this round:
  - Citations of Lloyd 2011 and Allen 2014 were screened by keyword, not read one by one.
  - Forward citations of Anderson 1995 and Kent 2002 were not tracked.
  - No expert was asked.

## Seventh round (2026-11-30): Theorem 10 (quantum fields) and the published results behind Theorems 8 and 10

**Searches.** P-CTC with quantum field theory and Reeh–Schlieder; P-CTC in algebraic QFT; Reeh–Schlieder with postselection and causality. Papers read: Tolksdorf–Verch 2018 (CMP 357, 319; arXiv:1609.01496, Sections 1–3 verbatim, the rest by summary) and Verch 2019 (arXiv:1904.02747, in full). Also checked: Fewster–Verch 2020 (arXiv:1810.06512, introduction verbatim), Yngvason 2005 (arXiv:math-ph/0411058, about 80% verbatim), Strohmaier–Verch–Wollenberg 2002 (arXiv:math-ph/0202003, about 45% verbatim), Fewster 2016 (arXiv:1601.06936, Section 2 verbatim). The papers were read through a fetch tool, and the parts read only in summary are marked in the ledger.

**Theorem 10 against the literature.**

| Part | Closest prior work | Status |
|---|---|---|
| 1(a)–(b): P-CTC moves every spacelike region unless C†C ∝ 𝟙 | Selective local operations change the causal complement through Reeh–Schlieder correlations; non-selective ones do not (Witten 2018; Fewster–Verch 2020, Section 3.3, read in summary only). The usual answer is that only the experimenter knows when the selection succeeded | **mechanism known**; applying it to P-CTC, where the rule imposes the selection and so removes that answer, was **not found** |
| 1(c)–(d): no paradox world in the vacuum; a vacuum-preserving local coupling is trivial | Separating property of the vacuum, textbook | **known mathematics**, application new as far as found |
| 2: PPS keeps every probe record | — | **not found** (depends on PPS, which was not found in earlier rounds) |
| 3: the state rule is undefined for field regions | Type III structure theorems; Tolksdorf–Verch 2018, Section 2.4, use them for D-CTC | **known mathematics**, application to world rules specific to this project |
| D-CTC with a field-region loop | Tolksdorf–Verch 2018: no exact D-CTC solution in states analytic in the energy (Reeh–Schlieder states), for a class of processes; approximate, classically correlated solutions exist under the split property; Verch 2019, Theorems 4.1–4.3 | **prior work, now cited** in Theorem 10. They do not discuss P-CTC or signalling |

**Corrections made to Theorem 10.**

- Type III₁ in general was attributed to Buchholz, D'Antoni and Fredenhagen 1987. That paper concerns hyperfiniteness; the type III₁ results are Fredenhagen 1985 and Buchholz–Verch 1996 (per Yngvason 2005).
- Fewster–Verch probes are quantum fields, not finite-dimensional systems. Theorem 10 now says the world-defining pointer must be a type I system, and cites Fewster–Verch for the framework.
- Strohmaier–Verch–Wollenberg's Reeh–Schlieder theorem is for states with the analytic microlocal spectrum condition on real-analytic spacetimes, not "many states".
- "The split factor is not unique" was not confirmed by any source read. The canonical factor of Doplicher–Longo is built with a reference vector (Fewster 2016, Section 2). The text now says only that.

**Published results behind Theorem 8(3), checked against their sources.**

- *PostBQP = PP* (Aaronson 2005, Theorem 4; Definition 1; Proposition 2): confirmed. The definition only asks for a postselection probability that is nonzero. The PP upper bound reduces to Hadamard and Toffoli gates, the gate set used in Theorem 8(3).
- *D-CTC = PSPACE* (Aaronson–Watrous 2009): confirmed. The definitions require the right answer for every fixed point (Sections 3 and 4). The upper bound (Theorem 5) computes Λ(σ), the projection of any σ onto the fixed points; with σ = 𝟙/n that is exactly the fixed point the `dctc` fallback selects, so Theorem 8(3)'s upper bound holds for this selection. The lower bound comes from the classical construction (Lemma 2, credited to Fortnow). Amplitudes are assumed rational.
- *Every U has a D-CTC fixed point* (Deutsch 1991): confirmed through Aaronson–Watrous, Section 4.3, which gives a proof for finite dimension. Deutsch's paper itself was not read.

## Eighth round (2026-11-30): forward citations of Anderson 1995 and Kent 2002

**Method.** Citation lists from Semantic Scholar and INSPIRE (INSPIRE by record id; the arXiv-keyed query returned unrelated papers). Anderson 1995: 13 citing papers in Semantic Scholar, 18 in INSPIRE (8 in both). Kent 2002 (PRA 72, 012108, 2005): 76 in INSPIRE, and the Semantic Scholar list was read in part. Abstracts were read for every citing paper on time loops, postselection, causality of modified quantum mechanics or Hartle's framework; abstract pages were opened where an abstract looked close. Fourteen Kent citers were seen by title only.

**Result: no citing paper proposes PPS.** The closest:

| Paper | What it does | Relation to PPS |
|---|---|---|
| Helou & Chen, arXiv:1709.06639 (2017) | "Causal-conditional" nonlinear quantum mechanics: measurement outcomes in the past light cone set the state that drives a nonlinear Hamiltonian; no superluminal signalling. Read to Section 3.3 verbatim, the rest by summary. Normalization is global (Eq. 18); postselection is a separate option, not adopted | **related idea, different setting**: record-conditioned and causal, but no time loops, no per-world renormalization, no fixed world weights |
| Everett, gr-qc/0410035 (PRD 69, 124023, 2004) | Two treatments of time-loop paradoxes: unitarity makes improbable events certain; a many-worlds treatment works only with strong macroscopic interactions | a critique using worlds, not a rule |
| Bub & Stairs, arXiv:1309.4751 (PRA 89, 022311, 2014) | A consistency condition picks an entangled or disentangled frame per time-loop model; signalling can persist through relayed messages | a no-signalling attempt for time loops, different mechanism |
| Rosenberg, hep-th/9707103 (1997) | Hartle's framework gives acausal effects in scattering | the problem PPS addresses (already in the sixth round) |
| Kent, arXiv:2010.11804 (2020); Miki et al., arXiv:2611.31247 (2026) | Local states defined by collapses or records in the past light cone (readout devices; gravity sourced by the conditional stress-energy) | record conditioning without time loops |

**Judgment.** The sixth round's placement stands: PPS sits between Anderson's causal fix (drop the selection) and Kent's record-conditioned nonlinearity, with Helou–Chen now added on Kent's side. Limits: the term "past-preserving selection" itself was searched only earlier (sixth round); abstracts, not full texts, for most citers; 14 Kent citers by title only.

## Ninth round (2026-11-30): an external literature audit, checked

**Source.** The user supplied an audit report produced with another tool (`C:\project\小工具\pps find\PPS_literature_audit.md`, not in this repository), which claims to have screened more than 550 papers citing 16 anchor papers, with six papers compared in the original. Its main claims were checked here against the papers themselves.

**Devin 2014 (arXiv:1405.6632, "Postselected quantum circuits", single author, v1 only, no journal): confirmed, and it is a partial precursor.** Section XIV ("Tourist trap"), read in the PDF text:

- It proposes, as a way to limit back-propagation in postselected circuits with a conditionally activated time machine, to fix the relative probability of the sub-ensemble in which a projection (the time machine) occurs and the one in which it does not, and to let postselection redistribute weight only inside sub-ensembles with the same set of projection events. Devin calls this the "insulation rule".
- Example (Eqs. 553–560): three Bell pairs, the projection applied only if the first two measured bits are 0. Global normalization gives p₀₀ = 1/7; the insulation rule keeps 1/4, the value without postselection. The audit's numbers are correct.
- He states that time-machine effects may still back-propagate, but do not "side-propagate" to branches without a time machine. In the example the third measured bit is still reweighted inside the 00 sub-ensemble.
- No causal structure (light cones), no general definition, no no-signalling theorem, no citation of Hartle or P-CTC in the parts read.

**Relation to PPS.** Same mechanism (fixed sub-ensemble weights, renormalization inside), coarser partition. PPS splits on every record outside J⁺(M), including the bits that Devin's rule still lets the loop reweight, and that refinement is what makes Theorems 0, 2 and 5 hold. The novelty claim must now read: the idea of renormalizing inside fixed-weight sub-ensembles appeared in Devin 2014 as an ad hoc rule; PPS defines the sub-ensembles by records outside the loop's causal future and proves the consequences.

**Other claims of the audit** (arXiv abstract pages checked):

| Paper | Check | Use |
|---|---|---|
| Ji, Lloyd, Wilde, arXiv:2509.08965, PRL 136, 230801 (2026), retrocausal capacity through noisy P-CTCs | exists; noisy P-CTC = postselected teleportation followed by a noise channel, globally normalized (Eq. 1). No vanishing-noise limit, paradox case or covariance argument in the part read (about 40 of 242 thousand characters) | related to Theorem 8: noisy P-CTCs are known; the limit and the derivation of the open loop were not found there |
| Cavalcanti, Menicucci, Pienaar, arXiv:1206.2725 (2012), the preparation problem | supported | PPS answers it in its own way: worlds are defined by records, so proper and improper mixtures are treated differently by construction |
| Shoshany & Stober, arXiv:2303.07635, Entropy 28, 1300 (2026), entangled timelines (E-CTC) | exists; abstract supports Everett branching with a pure-state consistency condition | a branching alternative to D-CTC, no postselection |
| Liu, Miao, Chen, Ma, arXiv:2207.05966, PRD 107, 024004 (2023) | exists; the audit omitted Ma | Kent–Helou–Chen line (record-conditioned nonlinearity) |
| Blanco-Romero & Almenares Mendoza, arXiv:2605.18640 (2026) | exists, preprint; modular lower bound on the postselection overhead of Reeh–Schlieder preparation | relevant to Theorem 10(1) |
| Bostelmann, Fewster, Ruep, arXiv:2003.04660, PRD 103, 025017 (2021); Jubb, arXiv:2106.09027 | exist; causal state updates in QFT | background for Theorem 10 |
| Carney, arXiv:2609.08716 (2026); Jean, Silva, Vilasini, arXiv:2508.02463 (2025) | exist; postselected-Bell equivalents of logically consistent loops and of multiple-time states | process-matrix line (linear, no renormalization) |
| Lloyd & Preskill, arXiv:1308.4209, JHEP 08 (2014) 126; Bousso & Stanford, arXiv:1310.7457, PRD 89, 044038 (2014) | exist; black-hole final-state projection | global postselection, no per-world rule |

**Not checked.** The audit's counts (more than 550 papers, 87 citers of Hartle) and its judgments on papers not listed above were not reproduced.

## Not yet checked

- ~~Full citation tracking forward from Lloyd 2011, Allen 2014 and Hartle 1994.~~ Done in the sixth round (Hartle 1994 in full; Lloyd 2011 and Allen 2014 by keyword).
- ~~Forward citations of Anderson 1995 and Kent 2002.~~ Done in the eighth round (abstract level; no PPS found).
- Asking researchers familiar with the CTC literature directly. This is the most reliable way to settle novelty.
