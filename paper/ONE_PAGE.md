# Past-preserving selection: a causal rule for postselected time loops — one-page summary

Steven Li (undergraduate student, Taiwan). Prepared with substantial AI assistance (Claude); no external review yet. Draft note: `paper/pps_note.tex`. Code, 354 tests and full proofs: https://github.com/Sharkeeeeeee/causal-loops-lab

**Problem.** The postselected model of closed timelike curves (P-CTC; Bennett–Schumacher, Svetlichny, Lloyd et al. 2011) outputs Cρ C†/Tr[CρC†] with C = Tr_loop U. It agrees with path integrals and with Hartle's 1994 framework, but its global normalization lets a loop change the probabilities of records in its past and at spacelike separation.

**Proposal (PPS).** Apply the P-CTC selection separately inside each world defined by records outside the loop's causal future, and keep each world's weight. Inside a world this is Hartle's Eq. (5.6). The difference is that the recorded past is never reweighted. Worlds where C kills the input fall back to the open loop (see 4).

**Results** (conditional on PPS; finite dimension unless stated).

1. **No signalling.** With a state-independent record basis, PPS is a fixed CPTP channel. The basis comes from the interactions: an interaction reads A in some basis iff its operator-Schmidt factors on A are normal and commute.
2. **H1′, H2′, H3′.** Each world shows only outcomes of consistent histories (amplitude consistency, in any loop basis). The loop conditions the future inside each world, never the recorded past. Ordinary quantum mechanics returns exactly when the loop does not act back. In spacetime, nothing outside J⁺(loop) changes, on any slice that contains all of the loop region or none of it.
3. **Uniqueness inside a world.** Assume the output is linear in the interaction (superposition of histories), covariant under local unitaries before and after the loop, and invariant under relabelling the loop. Then the rule is c·Tr_loop U, i.e. PPS. Without linearity, "history counting" satisfies every other condition and differs (4/5 vs 2/3 in an example).
4. **Paradox worlds and power.** A vanishing loop noise with no preferred basis gives the open loop (cut, fed 𝟙/n) as the output of worlds without a consistent history. With one loop and a recorded input, PPS decides exactly PP; a D-CTC fallback would give PSPACE.
5. **Choice of worlds.** Rules that pick a single basis of worlds must jump (a topological obstruction: S² → RP² is not null-homotopic). The mixture (1 − c)·pointer + c·state, with c the record overlap, is continuous for two-outcome readouts.
6. **Quantum fields** (algebraic QFT, loop external): a causality trilemma. By Reeh–Schlieder, P-CTC signals from the loop region L to every spacelike region R ⊂ L′ unless C†C ∝ 𝟙, with the vacuum supplying the entanglement (in a free-field example the change falls as r⁻⁴ and never vanishes). PPS with worlds defined by probe records completed outside J⁺(L) preserves those records' statistics (no L → L′ signalling), but lets a spacelike probe signal back to L (L′ → L) whenever P-CTC would alter it. A loop-side reduced-state rule is undefined because local algebras are type III.
7. **Hardware.** On ibm_kingston, with predictions fixed before submission, all 21 criteria pass. This shows the quantities are measurable, not which rule nature uses.

**Not settled.** The linearity assumption is assumed, not derived. The mixed rule does not yet cover unequal overlaps. PPS is discontinuous as C|k⟩ → 0. No two-way non-signalling version of PPS is found for a nontrivial local loop coupled to a Reeh–Schlieder vacuum (Result 6). Several loops are untreated. So is a field on a spacetime that itself contains the loop.

**Closest prior work found.** Hartle 1994 (the within-world rule); Devin 2014, arXiv:1405.6632 (an ad hoc "insulation rule": renormalize only inside sub-ensembles of fixed weight, defined by whether a time machine acts; it still reweights recorded outcomes inside them); Anderson 1995 (causality by dropping the selection); Kent 2005 and Helou–Chen 2017 (record-conditioned nonlinearity without signalling, no time loops); Tolksdorf–Verch 2018 (D-CTC in AQFT). The citers of Anderson and Kent were screened. Nothing found proposes PPS.

**Questions.**
1. Has PPS, or something equivalent, been proposed before?
2. Is Result 6's statement about P-CTC and Reeh–Schlieder known?
3. Is the linearity assumption in Result 3 reasonable, and is there a better argument for it?
