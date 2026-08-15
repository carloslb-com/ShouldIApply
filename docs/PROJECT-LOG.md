# ShouldIApply — Project log

**Project:** ShouldIApply — Compatibility assessor between a candidate profile and a job posting
**Author:** Carlos
**Started:** 2026-08-08
**Overall status:** F0 with a working skeleton, verified locally (2026-08-10): 8 tests green, `ruff` and `mypy --strict` clean. Next: T-006, rules in YAML.
**Log version:** 1.9

> [!NOTE]
> **This is a translated snapshot.** The canonical log is
> [`BITACORA.md`](BITACORA.md), in Spanish. This English version is regenerated
> on request, not maintained in parallel — for the same reason bilingual
> docstrings were rejected in X-009: two copies edited by hand always drift.
> If the two disagree, the Spanish one wins.

---

## Working rules

> Agreed on 2026-08-08. They apply to every working session on this project.

| # | Rule |
|---|------|
| 1 | Always consult the log before working. |
| 2 | Always keep it current, even with a minimal note. |
| 3 | Never make assumptions: always verify what is claimed. Where no data or sources are available, **state clearly that it is an assumption**. |
| 4 | Never take anything for granted: ask to clarify any ambiguity instead of interpreting unilaterally. |
| 5 | Research files get short, descriptive names. |
| 6 | Research files are stored in the project memory, in markdown. |
| 7 | The log overrides the conversation. If the chat contradicts it, the log wins and the discrepancy is resolved before continuing. |
| 8 | Changing a decision requires revoking the previous one in writing: mark it `[REVOKED]`, note the reason, and have the new entry reference the old one. |
| 9 | Every new idea enters the log as a proposal, not as code. |
| 10 | What failed gets logged too. |
| 11 | **A)** Code, file and folder names in English. **B)** Every function, class and project element carries a Google-style docstring in English. **C)** PEP 8 is followed, with mandatory type annotations and strict `mypy`. |

---

## How to use this log

**Identifiers.** Every entry carries an ID so it can be referenced from other sections:

| Prefix | Section |
|--------|---------|
| `T-###` | Task |
| `P-###` | Problem |
| `D-###` | Decision |
| `X-###` | Discarded |
| `N-###` | Note |
| `DT-###` | Technical debt |
| `I-###` | Research |

Numbers are never reused, even when an entry is revoked. A revoked entry is marked `[REVOKED]` and left in place, with a reference to what replaces it.

**Task states:** `PENDING` · `IN PROGRESS` · `DONE` · `BLOCKED` · `ABANDONED`

**When to write.** At the end of every working session, even if it is one line. A log that gets filled in "when something important happens" stays empty.

**Golden rule.** If a decision took more than ten minutes of thought, write it down. The version of you three months from now will not remember why.

---

## 0. Project phases

> Each phase ships working before the next one opens. Phases 5+ are conditional: they open only if a real need appears, not just in case.

| Phase | Goal | Status |
|-------|------|--------|
| **F0 — Foundations** | Pydantic data models + isolated rules engine, with tests. No LLM, no interface. | IN PROGRESS |
| **F1 — Minimal beta** | Hand-written YAML profile + paste posting text + copy-and-paste mode + text report. | PENDING |
| **F2 — Convenient input** | PDF import. Then image OCR. | PENDING |
| **F3 — Improvement suggestions** | Point 5 of the original brief, anchored to a closed catalogue. | PENDING |
| **F4 — Multi-engine** | API adapters (local, OpenAI-compatible, native). | PENDING |
| **F5 — Reverse mode** *(conditional)* | Assess N saved postings against the profile and rank them. | NOT OPENED |
| **F6 — Shareable rules** *(conditional)* | Only if someone asks for them. | NOT OPENED |
| **F7 — Agreement telemetry** *(conditional)* | Only if there are real users. | NOT OPENED |
| **F8 — Subjective questionnaire** *(conditional)* | Point 6 of the original brief. As a contrast layer, not a score. | NOT OPENED |

---

## 1. Tasks

| ID | Task | Phase | Status | Notes |
|----|------|-------|--------|-------|
| T-001 | Decide the project name | F0 | **DONE** | `ShouldIApply`. See D-016 and I-001 |
| T-002 | Create repository + `.gitignore` **before** the first commit | F0 | **IN PROGRESS** | Repo created and cloned. Commit of `.gitignore` and `.gitattributes` pending. See N-001 |
| T-018 | Fill in the repository description with the declared purpose | F0 | PENDING | It is read before the README. See D-011 |
| T-019 | Configure `git` with the GitHub `noreply` address | F0 | **DONE** | Verified 2026-08-09 in `git log`. No real address in the history |
| T-022 | Decide whether `BITACORA.md` is versioned in the repository | F0 | **DONE** | Yes, in `docs/BITACORA.md`. See D-022 |
| T-023 | Link the log from the README | F1 | **DONE** | Linked in the header and in design decisions |
| T-024 | Replace `<user>` with the real repository path in both READMEs | F1 | PENDING | Placeholder left deliberately |
| T-020 | Project scaffolding: `pyproject.toml`, virtual environment, `src/` layout, ruff/mypy/pytest configuration | F0 | **DONE** | Verified 2026-08-09: `pip install -e ".[dev]"` with no errors. See D-021 |
| T-021 | Decide where research files are backed up | F0 | **DONE** | Resolved by D-022: they go in git, inside `docs/research/` |
| T-003 | Define the `JobPosting` model (Pydantic) | F0 | **DONE** | `job_posting.py`. Name corrected to English per Rule 11A |
| T-004 | Define the `CandidateProfile` model (Pydantic) | F0 | **DONE** | `candidate_profile.py` |
| T-005 | Define the `Assessment` model (Pydantic) | F0 | **DONE** | `assessment.py`. Four states, see D-006 |
| T-006 | YAML rule schema + loading with `safe_load` | F0 | PENDING | See D-013 |
| T-007 | Rules engine: `(JobPosting, CandidateProfile) → Assessment` | F0 | **IN PROGRESS** | First rule verified on the author's machine on 2026-08-10. Remaining rules pending |
| T-008 | Engine tests with synthetic fixtures | F0 | **IN PROGRESS** | 8 tests green on the author's machine. They grow with every new rule |
| T-009 | Posting extraction prompt + output schema | F1 | PENDING | |
| T-010 | Tolerant parser for pasted responses | F1 | PENDING | See N-006 |
| T-011 | Text report generator | F1 | PENDING | |
| T-012 | Data paths with `platformdirs` | F1 | PENDING | See D-007 |
| T-013 | SQLite migrations with `PRAGMA user_version` | F1 | PENDING | See D-008 |
| T-014 | Initial golden set (20-30 hand-labelled pairs) | F1 | PENDING | See D-009 |
| T-015 | README: declared purpose + regulatory framework + disclaimer | F1 | **DONE** | `README.md` and `README.en.md` written on 2026-08-10. See D-011, D-024 |
| T-016 | `LICENSE` with AGPL-3.0 | F1 | PENDING | See D-005 |
| T-017 | Check the name at EUIPO once the service is available | F0 | PENDING | The only trademark check still missing. See I-001 |

---

## 2. Problems and solutions

> Format: **Problem** → **Cause** → **Solution applied** → **Why that one and not another** → **Outcome**.
> Problems that were **not** solved get logged too: knowing what was tried and failed is worth as much as knowing what worked.

### P-001 — `ModuleNotFoundError` on the first test run
- **Date:** 2026-08-10
- **Problem:** `pytest` failed with `No module named 'shouldiapply.engine.rules_engine'`.
- **Cause:** the file had been saved in a folder other than `src/shouldiapply/engine/`.
- **Solution applied:** move the file where it belongs.
- **How it was located:** by reading the traceback from the bottom up. The error occurred *inside* `engine/__init__.py`, not while importing `shouldiapply`, so the package was correctly assembled and what was missing was the specific module. Had the problem been about paths or installation, it would have failed on the first line.
- **Outcome:** 8 tests green.
- **Related to:** T-008

### P-002 — `ruff` flagged files with no final newline
- **Date:** 2026-08-10
- **Problem:** several warnings when running `ruff check`.
- **Cause:** files without a trailing newline (rule `W292`).
- **Solution applied:** add the final newline.
- **Why the rule exists:** POSIX defines a line of text as a sequence terminated by a newline. Without it, tools such as `cat`, `diff` or `git` show the last line glued to whatever follows, and `git` reports `\ No newline at end of file` on every diff.
- **Outcome:** `ruff` clean.
- **Related to:** D-021

<!--
### P-00X — Short title
- **Date:** YYYY-MM-DD
- **Problem:**
- **Cause:**
- **Solution applied:**
- **Why that one:**
- **Outcome:**
- **Related to:** T-###, D-###
-->

---

## 3. Decisions taken

### D-001 — Three-layer architecture
- **Date:** 2026-08-08
- **Decision:** The LLM extracts and normalises → a deterministic engine compares and decides → the LLM writes the explanation from the already-computed verdict.
- **Reason:** An LLM does not count years of experience correctly, is not reproducible across runs, and offers no way to justify what it said. The verdict must be auditable and testable.
- **Implementation:** Four modules communicating only through the Pydantic models: `extractor/`, `profile/`, `engine/`, `report/`. The engine knows nothing about LLMs, PDFs or OCR.
- **Useful consequence:** Switching AI engine does not alter the verdict. Variation between models affects extraction and narration, not the decision.

### D-002 — The LLM never decides
- **Date:** 2026-08-08
- **Decision:** The verdict comes exclusively from the rules engine.
- **Reason:** Reproducibility, traceability and attack surface. A poisoned rule at worst produces a wrong verdict; it executes nothing.
- **Implementation:** The engine only receives validated structures. Nothing unvalidated gets in.

### D-003 — Two separate containers by nature of the data
- **Date:** 2026-08-08
- **Decision:** Knowledge base (rules, equivalences, rubrics, red-flag catalogue) in **YAML versioned in git**. Personal data (CV, profile, postings, assessments) in **SQLite outside the repository**.
- **Reason:** Knowledge is small, hierarchical, mostly read, and needs to be diffable and publishable. Personal data is many records with queries and history. SQLite is binary: you cannot review what changed.
- **Implementation:** Layered configuration — `rules/base/` (ships with the app, replaced on update) and `rules/user/` (never touched). They merge on load; the user layer wins.
- **Clarification (2026-08-08, later):** folder names move to English per Rule 11A: **`rules/base/`** and **`rules/user/`**. Not a revocation: the substance is unchanged, only the spelling.

### D-004 — Copy-and-paste as the **default** mode
- **Date:** 2026-08-08
- **Decision:** The program generates a prompt the user pastes into whichever chat they like, and pastes the answer back. The API is the advanced option.
- **Reason:** It removes both the hardware barrier and the API-key barrier, and the user sees exactly what is sent — which matters when what travels is their CV. Fewer dependencies and fewer things to break.
- **Regulatory consequence:** In that mode the program **is not an AI system**: it is a prompt generator and a parser. The AI is supplied by the user, on their account and under their responsibility.

### D-005 — AGPL-3.0 licence
- **Date:** 2026-08-08
- **Decision:** AGPL-3.0 for the code.
- **Reason:** (a) It is a free and open-source licence, which preserves the Art. 2(12) AI Act exemption. (b) The network clause prevents anyone from running it as a paid service without releasing their changes. (c) Its sections 15 and 16 already carry the warranty disclaimer and limitation of liability.
- **Replaces:** the initial idea of a non-commercial licence. See X-006.
- **Positive side effect:** PyMuPDF (AGPL) stops being a licence-compatibility problem. See N-004.

### D-006 — Four verdict states, no single percentage
- **Date:** 2026-08-08
- **Decision:** Per requirement: `MET` · `PARTIAL` · `UNMET` · `NOT_STATED`. A summary of the form "4 of 5 mandatory". Never an "85% compatible".
- **Reason:** A single percentage fakes a precision that does not exist. `NOT_STATED` is the critical category: it separates "you don't have it" from "you didn't write it on your CV", and the second is actionable today.
- **Additional requirement:** Every verdict quotes the literal line of the posting and of the profile that support it. No citation, no verdict.

### D-007 — Data lives outside the installation directory
- **Date:** 2026-08-08
- **Decision:** `platformdirs` for the paths (`~/.local/share/...` on Linux, `%LOCALAPPDATA%` on Windows).
- **Reason:** It turns "update without touching the data" into a non-problem: the whole application can be deleted and reinstalled.

### D-008 — Schema migrations, not manual detachment
- **Date:** 2026-08-08
- **Decision:** `PRAGMA user_version` + migration scripts in order, inside a transaction, after a timestamped backup.
- **Reason:** It is ~50 lines and covers the whole case. Alembic only if the project grows.

### D-009 — Golden set instead of training
- **Date:** 2026-08-08
- **Decision:** 20-30 hand-labelled posting/profile pairs. Run every time a prompt or a rule is touched.
- **Reason:** It is the only way to know whether a change improves or degrades things. Without it you advance blind, believing you are improving.
- **Note:** If external contributions ever appear, this also becomes a security control against semantic poisoning of rules.

### D-010 — Everything local, no telemetry
- **Date:** 2026-08-08
- **Decision:** No data leaves the machine. No accounts, no server, no automatic uploads.
- **Reason:** It is what holds up the entire regulatory and privacy position. If telemetry ever exists, it will be explicitly opt-in, off by default, and with a "show me what would be sent" button.

### D-011 — Declared purpose: self-assessment by the candidate
- **Date:** 2026-08-08
- **Decision:** The README states expressly that the tool is intended for a person to assess their own profile, not for an employer to evaluate candidates.
- **Reason:** The Annex III 4(a) classification depends on the intended purpose, and the author is the one who writes it. This declaration does more legal work than the licence.
- **Implementation:** A notice inside the application as well: indicative, does not transmit results to third parties, does not replace a professional's judgement.

### D-012 — Improvement suggestions are anchored to a closed catalogue
- **Date:** 2026-08-08
- **Decision:** The LLM writes, but the catalogue decides what may be recommended (Spanish vocational certificates, SEPE occupational families, verified free training).
- **Reason:** In free generation the model invents non-existent courses, certificates and academies, all perfectly credible-looking.
- **Detail:** Distinguish a fixable gap (a 40-hour course) from one not fixable in the short term (a degree, a language from zero to C1). Every suggestion carries a time horizon.

### D-013 — Rules cannot express behaviour
- **Date:** 2026-08-08
- **Decision:** `yaml.safe_load()` always. Never `pickle`, never `eval`. Strict schema with Pydantic. No regex from third-party rules, or with a timeout.
- **Reason:** The point is not to validate that a rule is safe, but that it *cannot* express anything dangerous. If a rule only admits `{field, operator ∈ closed set, value}`, there is no gap to put code in.

### D-014 — PEP 8 with strict typing
- **Date:** 2026-08-08
- **Decision:** `snake_case` for variables and functions, `CapWords` for classes. Mandatory type annotations on all signatures. `ruff` for linting and formatting, `mypy` in strict mode.
- **Reason:** The goal was always knowing what each element contains. Tool-verified typing achieves that better than a naming convention, and cannot go stale after a refactor.
- **Replaces:** the initial Hungarian-notation proposal. See X-008.

### D-015 — Language by audience
- **Date:** 2026-08-08
- **Decision:**
  - Code, file names and docstrings → **English**, Google style.
  - README, interface and user-facing messages → **Spanish**.
  - Domain glossary → **bilingual**, explaining the concept rather than just the equivalence.
- **Reason:** Each audience reads different things. Docstrings are read by whoever extends the code; the interface is read by a student at a Spanish academy.
- **Discarded:** inline bilingual docstrings. They duplicate every block, clutter the IDE tooltip, and in practice one of the two versions stops being updated. See X-009.
- **Deferred:** Sphinx + autodoc + `sphinx-intl` if API documentation in both languages is ever wanted.
- **Clarification (2026-08-10, later):** `README.en.md` is added for the portfolio's international audience. **Not a revocation:** Spanish remains canonical and is the one linked first. See D-024.

### D-016 — Project name: ShouldIApply
- **Date:** 2026-08-08
- **Decision:** The project is called **ShouldIApply**.

| Element | Name |
|---|---|
| Project / repository | `ShouldIApply` |
| PyPI distribution | `shouldiapply` |
| Import package | `shouldiapply` |
| Commands | `shouldiapply` (main) and `sia` (short alias) |
| Internal modules | `snake_case` — `rules_engine.py`, `job_posting.py`… |

- **Reason:** It is literally the question the user asks themselves. It makes clear whose side the tool is on — reinforcing D-011 — and does not sound like HR screening software. It explains itself without a tagline.
- **On package names:** PEP 8 allows underscores in **modules** where they improve readability, but discourages them in **packages**. Hence the top-level package is one piece (`shouldiapply`) while internal modules do use underscores.
- **On the `sia` alias:** the literal command is free. Sia (sia.tech) exists, a decentralised storage platform, but its binaries are `siad` and `siac`. Both commands are registered so that if `sia` ever collides on some system, the full name still works.
- **Discarded:** *Smart Job Evaluator* ("smart" is filler and "evaluator" sounds like screening), *Ayudante laboral* (breaks Rule 11A), *JobSeeker's Helper* ("helper" is empty, the apostrophe is awkward), *SiGePro* (names the mechanism, which is the most provisional part of the project), *FitCheck* (search results polluted by current slang).
- **Verification:** See I-001.

### D-017 — F0 start: minimal models that grow with the engine
- **Date:** 2026-08-08
- **Decision:** Start from **minimal** Pydantic models (only the fields the first rules demand) and grow them alongside the engine. A field enters the model when a rule needs it, not before.
- **Reason:** It dodges the failure mode of both pure approaches. Defining all models first is designing in the abstract and half of it is wasted; starting from the engine with `dict` leaves `mypy` with no coverage and collides head-on with D-014.
- **Concrete starting point:** `Requirement`, `JobPosting`, `CandidateProfile`, `Verdict`, `Assessment`, and **a single rule** (exact skill match) with its test green.
- **Design constraint:** the mandatory/desirable distinction is first-class in the model, not an optional field added later. See N-005.
- **Exploitable advantage:** `model_json_schema()` generates the JSON schema from the model itself, so the extraction prompt cannot drift out of sync with the data structure.
- **Discarded:** complete models first (designing in the abstract), engine first with dictionaries (incompatible with strict `mypy`). See X-010.

### D-018 — Public repository from the start
- **Date:** 2026-08-09
- **Decision:** The GitHub repository is **public** from creation, with AGPL-3.0 selected in the creation form itself.
- **Reason:** It keeps the Art. 2(12) AI Act exemption alive, which only covers free and open-source licences. And it fits the project's FOSS stance.
- **Accepted consequence:** the author is a provider for Art. 3(3) purposes from this moment. No relevant obligations while the system is not high-risk, which is what D-011 sustains.
- **Exploitable advantage:** GitHub Actions offers unlimited minutes on public repositories, including Windows, Linux and macOS runners. That is what makes D-019 viable.

### D-019 — Packaging scope by operating system
- **Date:** 2026-08-09
- **Decision:**

| System | Distribution |
|---|---|
| Windows | Packaged installer, with Python and dependencies inside. **Priority.** |
| Linux | Optional packaging. Source (`pipx`) as the main route. |
| macOS | **Source only.** No binary. |

- **Reason:** This is not a resource limitation, it is a platform one. On Windows the user can bypass the SmartScreen warning; on macOS, Gatekeeper blocks any un-notarised application outright, and notarisation requires the Apple Developer Program ($99/year). Besides, the audience that needs the installer is on Windows: whoever uses Linux or macOS knows how to run `pipx install`.
- **On not owning a Mac:** GitHub Actions allows building and running `pytest` on macOS runners without the hardware. The obstacle is not building, it is distributing.
- **To be assessed:** code signing on Windows. Unsigned, SmartScreen will warn. Certificates cost money and the decision is deferred until there are real releases.
- **Phase:** not F0 or F1. It enters when there is something to package.

### D-020 — [REVOKED] Research files do not go in the public repository
- **Date:** 2026-08-09
- **Decision:** The files in `research/` stay out of the public repository. They are added to `.gitignore`.
- **Reason:** They are internal working material. Including them weighs the repository down without helping either the user or a reviewer.
- **Exception:** a specific research file will be included if there is a reason that justifies it.
- **Pending:** where they are backed up then. Leaving them only in the local folder leaves them without history or backup. Options on the table: a separate private repository, or an external folder with own copies. Logged as **T-021**.
- **Unresolved:** whether `BITACORA.md` follows the same criterion or goes to the public repository. Pending the author's decision.
- **REVOKED on 2026-08-09.** Reason: the author decides that process documentation does add public value and that git is the best available backup. Superseded by **D-022**.

### D-021 — Scaffolding: `src/` layout and a linter that enforces the project's own rules
- **Date:** 2026-08-09
- **Decision:** `src/shouldiapply/` layout instead of flat. `pyproject.toml` with `hatchling`, `ruff`, strict `mypy` and `pytest`.
- **Reason for `src/`:** it prevents Python from importing the package from the working directory without installing it, the usual cause of "works on my machine".
- **Exploited detail:** ruff's `N`, `D` and `ANN` rule sets make the linter automatically enforce Rules 11.B, 11.C and D-014. Conventions stop depending on discipline.
- **Minor decisions taken:** `requires-python = ">=3.11"` (not 3.14, so as not to exclude users for no gain); dependencies limited to `pydantic` and `pyyaml` in F0; the `shouldiapply` and `sia` commands commented out until `cli.py` exists.
- **VS Code:** `.vscode/settings.json` and `extensions.json` are versioned; the rest of `.vscode/` is ignored.

### D-022 — Process documentation is versioned under `docs/`
- **Date:** 2026-08-09
- **Decision:** The log and the research files go into the public repository, inside `docs/`, grouped by type:

```
docs/
├── BITACORA.md
├── research/       # Own research (I-###)
└── reference/      # Cards for external reference sources
```

- **Revokes:** D-020, which kept them out as dead weight.
- **Reason for the change:** they are the highest-value part for the portfolio, not dead weight (see N-011). And git incidentally solves the backup question D-020 left open.
- **Consequence:** `research/` is removed from `.gitignore`. T-021 and T-022 are closed.
- **New constraint:** `reference/` does not accept copies of third-party documents without a licence that permits it. Cards with a link, a summary and a consultation date are stored instead. Same criterion as N-003.
- **Accepted caveat:** the log is now public. It is worth checking before every `push` that nothing personal has slipped in.
- **`docs/` and not `documentation/`:** it is the dominant convention and the default path for Sphinx, MkDocs and GitHub Pages.

### D-023 — Evidence is enforced at model level, not by convention
- **Date:** 2026-08-09
- **Decision:** `Verdict` refuses to be constructed if a `MET` or `PARTIAL` verdict carries no `profile_evidence`, and if a `NOT_STATED` one does carry it. A Pydantic validator, not a comment.
- **Reason:** D-006 says "no citation, no verdict". Leaving it as a convention means that one day it gets broken without anyone noticing. As a validator, it is impossible.
- **Detail:** the models are `frozen=True`. They flow between layers without anyone being able to mutate them on the way.
- **Note:** text normalisation happens in model validation, not in the engine. That way the engine only ever sees comparable values and cannot forget to normalise.

### D-024 — English versions are snapshots, not maintained copies
- **Date:** 2026-08-10
- **Decision:** `README.en.md` and `docs/PROJECT-LOG.md` exist, but Spanish is the original. The English version is regenerated **on request**, not edited in parallel.
- **Reason:** it is exactly the failure mode behind X-009. Two hand-edited documents diverge, and the log grows every session. Maintaining 540 duplicated lines guarantees one goes stale without anyone noticing.
- **Implementation:** a notice inside `PROJECT-LOG.md` stating that it is a translation, which one is canonical, and that Spanish wins on disagreement. The reader knows what they are reading.
- **Consequence:** the cost of the English version is zero until it is requested. No recurring per-session work.
- **File name:** `PROJECT-LOG.md` rather than `BITACORA.en.md`, because Rule 11A requires English file names and the original keeps its name per D-022.

---

## 4. Notes

- **N-001 — `.gitignore` from the first commit, not later.** The SQLite database will contain a full CV, work history, salary expectations, applications sent and rejections. Git does not forget and cleaning the history afterwards is painful.
- **N-002 — Synthetic fixtures for demos and tests.** A "Juan Ejemplo" with an invented CV. No personal data in the README screenshots.
- **N-003 — Do not version real imported postings.** They carry their own copyright, however theoretical the risk.
- **N-004 — Library licences.** pdfplumber (MIT) and pypdf (BSD) are fine. PyMuPDF is AGPL: compatible now that the project is too, but worth staying aware of. PaddleOCR is Apache 2.0.
- **N-005 — Mandatory vs. desirable is the highest-value extraction in the project.** Spanish job adverts mix "imprescindible", "requisitos mínimos", "se valorará" and "deseable", and sometimes slip a genuinely excluding requirement into the desirable section. Without that distinction, any result is noise. This is where almost every naive implementation fails.
- **N-006 — The pasted-response parser must be tolerant.** Models add preambles, markdown blocks and commentary. Extract the first valid JSON block and ignore the rest. Readable error message, not a stack trace.
- **N-007 — Record which engine produced each assessment** and show it in the report. Honest towards the user and useful for knowing which models work well with the prompts.
- **N-008 — Assess the posting too, not only the candidate.** A posting with 22 requirements does not mean the candidate does not fit: it means nobody fits. Reuse the red-flag catalogue.
- **N-009 — CV recommendation.** There are three targeted CVs. The tool can indicate which of the three to send and which specific line is missing to cover a `NOT_STATED`.
- **N-010 — Users' hardware.** A local model demands resources many machines do not have. It is the main reason behind D-004.
- **N-011 — Portfolio value.** The design-decisions section of the README weighs more than the code, and especially explaining **why fine-tuning was discarded**. Explaining why something was not done demonstrates judgement; implementing demonstrates execution. The former is scarcer.
- **N-012 — The email address goes inside every commit, forever.** If `git` is configured with a real address, it is embedded in the public history and is traceable. Use GitHub's `noreply` (*Settings → Emails*). Changing it later does not rewrite what is already done.
- **N-013 — Python 3.14: F0 and F1 dependencies verified.** Checked on 2026-08-09 against the PyPI API: `pydantic-core`, `pyyaml` and `mypy` have a `cp314` wheel; `ruff` ships an ABI-independent binary; `pydantic`, `pytest`, `platformdirs`, `pdfplumber`, `pypdf`, `typer` and `rich` are pure Python. **Not verified:** PaddleOCR or PyMuPDF, which belong to F2.
- **N-015 — OneDrive and the Desktop on Windows.** `Desktop` is often synced with OneDrive. A `.venv` is thousands of small files: syncing them causes locks and slowness. The project must live outside synced folders.
- **N-016 — The log has to be uploaded by hand.** The files in the project memory are read-only copies for the assistant: its edits do not come back on their own. After each session, replace the file in the project memory or the next session will start from an old version.
- **N-014 — Free zone in the repository.** The `local/`, `scratch/` and `private/` folders are in `.gitignore`. Real CVs and postings go there during testing, so it need not be thought about each time.

---

## 5. Discarded (and why)

> Serves to avoid re-litigating in three months something already settled, and is direct material for the README.

### X-001 — Fine-tuning the model
- **Reason:** It teaches format and style, not judgement. It requires hundreds of labelled pairs that do not exist, and creating them would be 90% of the project. With few examples it overfits and gets worse.
- **Alternative adopted:** D-003 + D-009.
- **Reopening condition:** ~300-500 corrected pairs accumulated. That is why every assessment **and its human correction** is stored from day one, through two-stage promotion (raw correction in the personal database → generalisable, anonymous lesson promoted to the knowledge base).

### X-002 — Cloud API as the default mode
- **Reason:** It would mean other people's CVs going out to a third party. The local design is not a technical preference: it holds up the whole position.
- **Alternative adopted:** D-004.

### X-003 — Own dependency repository
- **Reason:** PyPI already fulfils that function, with its verification infrastructure. `requirements.txt` with pinned versions and hashes.

### X-004 — Auto-updater
- **Reason:** It needs cryptographic signing, verification before execution, downgrade protection and recovery from a half-applied update. It is a project in itself, and the only piece where an own bug becomes someone else's security problem.
- **Substitute:** `git pull` or downloading the GitHub release. Manual and visible.
- **Reopening condition:** real users who cannot run `git pull`.

### X-005 — Single percentage score
- **Reason:** Faked precision. See D-006.

### X-006 — Non-commercial licence
- **Reason:** It is neither a free nor an open-source licence, which would remove the Art. 2(12) AI Act exemption. It would also block legitimate uses.
- **Superseded by:** D-005.

### X-007 — Automatic rule synchronisation between installations
- **Reason:** It is literally a backdoor. If shared rules ever exist, it will be by pull request with human review, like uBlock filter lists or Sigma rules.

### X-008 — Hungarian notation in variable names
- **Reason:** It clashes with PEP 8 (which reserves CamelCase for classes), duplicates what the type annotations already say, can end up lying after a refactor with nothing to warn you, and linters flag it by default. The bigger problem: the field names of a Pydantic model are the keys of the YAML, so the notation would leak into the rule files, which per D-003 must be readable and shareable.
- **Superseded by:** D-014.

### X-009 — Inline bilingual docstrings
- **Reason:** They duplicate every block, clutter the IDE tooltip and force editing twice. In practice one version stops being updated and they end up contradicting each other, which is worse than having them in a single language.
- **Superseded by:** D-015.

### X-010 — Rules engine over untyped dictionaries
- **Reason:** Without models, `mypy` covers nothing: a key misspelled in one place and correct in another goes unnoticed. Incompatible with the strict mode D-014 requires.
- **Superseded by:** D-017.

## 5.1 Open proposals

> Ideas logged per Rule 9: they enter here, not into the code.

### PROP-001 — Rewrite the program in Rust
- **Date:** 2026-08-10
- **Premise:** compile to a native binary for Windows and Linux, seeking speed, less memory and simpler distribution.
- **Status:** DISCARDED FOR NOW, not closed.
- **What it does not bring:** speed. The bottleneck is not Python: it is the user reading, the LLM call, and PDF extraction or OCR. The rules engine compares twenty requirements against fifty skills in microseconds. Optimising that is invisible. Same with memory: ~60 MB versus ~5 MB is not noticeable in an occasionally-used tool.
- **What it would bring:** distribution. A 5-15 MB binary versus 40-80 MB from PyInstaller, instant startup, no runtime, and fewer antivirus false positives.
- **What it would cost:** `serde`, `rusqlite` and `serde_yaml` cover F0 and F1 without trouble, but **[ASSUMPTION, unverified]** Rust has no mature equivalents of pdfplumber or PaddleOCR, which belong to F2. And the learning curve would turn the project into "learning Rust" before reaching F1.
- **Premise corrected:** a Mac is not needed to compile Rust for macOS. The obstacle remains notarisation, not compilation. See D-019.
- **Intermediate alternative to evaluate first:** **Nuitka**, which compiles Python to C and produces a real binary. Lighter and faster to start than PyInstaller, without changing language.
- **Exploitable detail if ever reopened:** D-001 isolates the deterministic engine, so **only the engine** could be ported to Rust and called with PyO3, without touching the rest. Although that is precisely the part that needs it least.
- **Reopening condition:** that the Windows installer proves unacceptable in practice **and** that Nuitka does not solve it.

---

## 6. Regulatory framework and licence

> Consolidated references so they need not be hunted down again.
> **This is not legal advice.** Verify before taking anything for granted, especially given the "Digital Omnibus" package under discussion, which could affect the high-risk regime's timelines.

| Reference | Content | Relevance |
|---|---|---|
| Regulation (EU) 2024/1689, Art. 2(10) | Exclusion: personal non-professional use by natural persons | Covers the end user |
| Art. 2(12) | Exclusion: free and open-source licences, except high-risk | Reason for D-005 |
| Art. 3(3) | Definition of provider; includes making available free of charge | One is a provider from the moment the repo is public |
| Art. 6(2) | High-risk classification by reference to Annex III | |
| Annex III, point 4(a) | Recruitment, selection and evaluation of candidates | The declared purpose seeks to stay outside this |
| — | Full high-risk obligations from 2 August 2026 | |
| AGPL-3.0, sections 15 and 16 | Warranty disclaimer and limitation of liability | Already covers the disclaimer |

**Note:** a limitation of liability cannot exclude liability towards consumers in the EU for intent or gross negligence. Practically irrelevant for this project, but do not word it as if it were a full shield.

**The line that is not crossed:** the result does not leave the user's machine. If someone in an organisation gets to see the reports, or a placement agency uses them to decide who to send to which vacancy, the entire classification changes.

---

## 7. Glossary

> Terms that have already been confused once.

| Term | What it is here | What it is **not** |
|---|---|---|
| **Knowledge base** | Rules, equivalences, rubrics and catalogues in YAML. Declarative knowledge, versionable and diffable. | Not "training". There are no model weights. |
| **Application code** | Python and dependencies. Replaced on update, with no data inside. | Not "runtime" (which means "at execution time"). |
| **Personal data** | CV, profile, postings, assessment history. Never leaves the machine. | |
| **Provider** (AI Act) | Whoever develops and makes the system available, even for free. | |
| **Deployer** (AI Act) | Whoever runs it under their authority. Here, the user themselves. | |
| **Mandatory / desirable** | Essential requirement vs. scoring merit. | |
| **Golden set** | Hand-labelled posting/profile pairs used as a reference. | Not a training set. |
| **Two-stage promotion** | Raw correction with personal context → generalisable anonymous lesson. | |

### 7.1 Domain glossary ES → EN

> Fixed **before** the first line of code was written, so the same concept does not end up with two different names in two modules.
> The explanation column is what actually helps someone outside Spain: translating the word does not convey the concept.

| Spanish | Identifier in code | What it is |
|---------|--------------------|------------|
| Oferta de empleo / anuncio | `job_posting` | The text published by the company. |
| Perfil laboral / ficha del trabajador | `candidate_profile` | Structured data about the person. |
| Requisito excluyente | `mandatory_requirement` | Essential. Failing it rules the candidate out. |
| Requisito valorable | `desirable_requirement` | A merit that scores but does not disqualify. Appears in adverts as "se valorará" or "deseable". |
| Evaluación | `assessment` | Result of comparing profile and posting. |
| Veredicto | `verdict` | State of one specific requirement. |
| Cumple / Parcial / No cumple / No consta | `MET` / `PARTIAL` / `UNMET` / `NOT_STATED` | `NOT_STATED` = the data does not appear in the profile, distinct from not having it. |
| Carencia | `gap` | Difference between what is required and what is offered. |
| Señal de alarma | `red_flag` | Indication of a problematic posting. |
| Base de conocimiento | `knowledge_base` | Rules and catalogues in YAML. |
| Motor de reglas | `rules_engine` | Deterministic layer that emits the verdict. |
| Catálogo de mejoras | `improvement_catalog` | Closed set of recommendable training (see D-012). |
| Horizonte temporal | `time_horizon` | How long it takes to close a gap. |
| Certificado de profesionalidad | `vocational_certificate` | Official Spanish qualification certifying an occupational competence, issued within the SEPE framework. **Has no direct equivalent outside Spain.** |
| Familia profesional | `occupational_family` | Official grouping of qualifications by sector in the Spanish catalogue. |
| Agencia de colocación | `placement_agency` | Entity authorised for employment intermediation. Regulated; see section 6. |

---

## 8. Known technical debt

> Things deliberately done quickly, to revisit later. Different from a pending task: this already works, but not as it should.

*(no entries yet)*

<!--
### DT-001 — Title
- **Date:** YYYY-MM-DD
- **What was done quickly:**
- **How it should be:**
- **What triggers fixing it:** (condition that forces the fix)
- **Estimated cost of fixing it:**
-->

---

## 9. Research

> Index of the research carried out. The content lives in its own markdown; only the record of what was asked, why, and where it is stays here.
>
> **Short, descriptive names.** File format: `docs/research/I-###-short-name.md`

| ID | Name | What is requested | Why | File | Date | Status |
|----|------|-------------------|-----|------|------|--------|
| I-001 | Name availability | Check whether `ShouldIApply` is taken as a package, repository or trademark | T-001 could not be closed without knowing whether the name was free; changing it later forces renaming the package, commands and repository | `docs/research/I-001-name-availability.md` | 2026-08-08 | COMPLETED |

**States:** `REQUESTED` · `IN PROGRESS` · `COMPLETED` · `DISCARDED` · `EXPIRED`

### Structure of each research file

```markdown
# I-### — Short name

- **Requested:** YYYY-MM-DD
- **Reason:** which decision or task depends on this
- **Specific question:** one only, worded without ambiguity
- **Status:** ...
- **Review before:** YYYY-MM-DD  ← see note on expiry
- **Related to:** T-###, D-###

## Conclusion
(What answers the question, in three lines or fewer.)

## Findings
Each claim marked with its nature:
- **[VERIFIED]** — with a cited source and link.
- **[INFERRED]** — deduced from verified data; the reasoning is explained.
- **[ASSUMED]** — no source available. Marked in capitals, per Rule 3.

## Sources
| # | Source | Publication date | Consultation date | Reliability |

## What could not be established
(Mandatory section. A known gap is worth more than a forgotten one.)
```

### Note on expiry

Part of this project's material is regulatory and in motion (Digital Omnibus, Commission guidance, high-risk regime timelines). Research from August 2026 on that may be out of date by December.

That is why each research file carries a **date of completion** and a **review date**. When consulted past that date, it is marked `EXPIRED` and redone, rather than taken at face value.

---

## Release history

| Version | Date | Changes |
|---------|------|---------|
| — | — | No releases yet |
