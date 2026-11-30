# Research note draft

`pps_note.tex`: "Past-preserving selection: a causal rule for postselected time loops". Drafted 2026-11-30 with AI assistance (Claude). **Not submitted, not externally reviewed, not yet compiled** (no TeX engine on the drafting machine).

It states Theorems 0–3, 5, 6, 8, 9 and 10 of [ctc/THEOREMS.md](../ctc/THEOREMS.md) and the preregistered hardware run; the appendix gives the proofs, and the repository has the numerical checks.

## Before submitting

1. **Compile** (`pdflatex pps_note.tex` twice, or Overleaf) and fix any LaTeX errors.
2. ~~Check the references.~~ All entries were checked against arXiv, Crossref or INSPIRE on 2026-11-30 (journal, volume, page, arXiv id).
3. **Author line and affiliation**: confirm the name and affiliation, and whether to give a contact address.
4. **AI disclosure**: the footnote states the AI assistance. Check arXiv's current policy on AI-assisted papers; an AI system cannot be listed as an author.
5. **Endorsement**: a first submission to quant-ph or gr-qc normally needs an endorser.
6. **Expert reading first** (ROADMAP, phase 2): send the one-page summary ([ONE_PAGE.md](ONE_PAGE.md)) with the email in [EMAIL_DRAFT.md](EMAIL_DRAFT.md) to people who know the CTC literature, before posting.
7. **Numbers**: the table and the field-example formulas must match `ctc/hardware/README.md` and `ctc/tests/test_qft.py`. Rerun `python -B ctc/ledger/check_ledger.py --run` before submission.
