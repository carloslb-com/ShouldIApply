<div align="center">

# ShouldIApply

**Is this job worth applying for?**

A local tool that compares **your own profile** against a job posting and tells
you, requirement by requirement, where you fit and where you don't.

[![License: AGPL v3](https://img.shields.io/badge/License-AGPL_v3-blue.svg)](LICENSE)
[![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-blue.svg)](https://www.python.org/)
[![Status: F0](https://img.shields.io/badge/Status-F0_foundations-orange.svg)](docs/PROJECT-LOG.md)
[![No telemetry](https://img.shields.io/badge/Telemetry-none-brightgreen.svg)](#privacy)

[Español](README.md) · [Project log](docs/PROJECT-LOG.md)

</div>

---

> [!IMPORTANT]
> **Declared purpose.** This tool is intended for **a person assessing their own
> profile** against a job posting. It is **not** intended for a company, a
> recruitment agency or any third party to evaluate, screen or rank candidates.
>
> See [Regulatory framework](#regulatory-framework).

> [!WARNING]
> **Work in progress.** At the moment there are data models, a first engine rule
> and its tests. **There is nothing installable or usable yet.** This README
> describes the design, not a finished product.

---

## The problem

You read a posting with eighteen requirements. You meet some, you don't meet
others, and you're unsure about a few. You decide in thirty seconds, on
instinct, whether to send your CV.

And there's a question almost nobody asks: of the requirements you think you
don't meet, **how many do you actually not meet, and how many did you simply
not write down on your CV?**

The second category is fixable this afternoon. The first one isn't.

## What it does

It compares a posting against your profile and returns a verdict for each
requirement, quoting the exact line that supports it on both sides.

| Verdict | Meaning |
|---|---|
| `MET` | Your profile satisfies it. |
| `PARTIAL` | It satisfies it in part. |
| `UNMET` | Your profile states something that fails it. |
| `NOT_STATED` | **Your profile says nothing about it.** |

`NOT_STATED` is the category that justifies the project. Not *having* a driving
licence is not the same as not having *written down* whether you have one.

**There is no percentage score.** An "85% match" fakes a precision that does not
exist. The summary reads like `3 of 5 mandatory requirements`.

## How it works

Three layers, and the middle one is the one that decides:

```
   ┌──────────────┐      ┌─────────────────┐      ┌──────────────┐
   │ 1. EXTRACTION│      │ 2. RULES        │      │ 3. NARRATION │
   │              │ ───► │    ENGINE       │ ───► │              │
   │  An LLM reads│      │                 │      │  An LLM      │
   │  and structs │      │  Deterministic. │      │  explains    │
   │              │      │  It decides.    │      │  the verdict │
   └──────────────┘      └─────────────────┘      └──────────────┘
                          ▲
                          └── No AI here.
                              Same input, same output, always.
```

**The language model never decides.** It extracts and it narrates. The verdict
comes from a deterministic engine that is reproducible and covered by tests.
Switching AI models does not change the outcome.

## Privacy

- **Everything runs on your machine.** No accounts, no server, no automatic uploads.
- **No telemetry of any kind.**
- **Copy-and-paste mode by default:** the program produces a text you paste into
  whichever AI chat you prefer, and you paste the answer back. You see exactly
  what gets sent, because you are the one sending it.
- Your CV and application history live outside the installation directory, and
  never inside the repository.

## Design decisions

The most interesting part of this project is not what it does, but what it
deliberately **does not** do.

<details>
<summary><b>Why the model is never fine-tuned</b></summary>

<br>

Fine-tuning teaches format and style, not judgement. Improving actual judgement
would require hundreds of hand-labelled posting/profile pairs, and creating them
would be 90% of the project. With few examples, the model overfits and gets
worse.

**Instead:** a declarative knowledge base in YAML — rules, equivalences,
catalogues — versioned in git. Because it isn't model weights, it can be read,
diffed, reviewed and shared. What looked like a limitation turns out to be the
advantage.

Plus a golden set of hand-labelled pairs, run every time a rule changes, so that
improvement is measured rather than assumed.

</details>

<details>
<summary><b>Why the AI doesn't produce the verdict</b></summary>

<br>

A language model miscounts years of experience, is not reproducible across runs,
and offers no way to justify why it said what it said.

The verdict has to be auditable and testable. So a deterministic engine emits it,
and the AI only handles what rules cannot: recognising that "gestión de redes
sociales" and "community management" are the same thing.

**Side effect:** a malicious rule can at worst produce a wrong verdict. It cannot
execute anything.

</details>

<details>
<summary><b>Why copy-and-paste instead of an API</b></summary>

<br>

A cloud API would mean CVs leaving for a third party. A local model demands
hardware many people don't have.

Copy-and-paste mode removes both barriers: it works on any machine, needs no API
key, and the user literally sees the text being sent.

It also has an elegant consequence: in that mode the program **is not an AI
system**. It is a prompt generator and a response parser. The AI is supplied by
the user, on their own account and under their own responsibility.

</details>

<details>
<summary><b>Why there is no compatibility percentage</b></summary>

<br>

Because it would be a lie. A single number aggregates things that aren't
aggregable — a mandatory requirement and a desirable one do not weigh the same —
and conveys a precision the data cannot support.

`3 of 5 mandatory` says exactly what is known. `62% compatible` says more than is
known.

</details>

<details>
<summary><b>Mandatory versus desirable</b></summary>

<br>

Spanish job adverts mix "imprescindible", "requisitos mínimos", "se valorará" and
"deseable". Sometimes a genuinely excluding requirement is buried inside the
desirable section.

Without that distinction, any result is noise. So it isn't an optional flag added
later: it lives in the data model from the first line of code.

</details>

The full reasoning — including what was tried and failed — is in the
[project log](docs/PROJECT-LOG.md).

## Status

| Phase | Content | Status |
|---|---|---|
| **F0** | Data models and rules engine with tests | In progress |
| **F1** | Minimal beta: YAML profile, paste posting, text report | Pending |
| **F2** | PDF import and image OCR | Pending |
| **F3** | Improvement suggestions anchored to a closed catalogue | Pending |
| **F4** | API adapters (local, OpenAI-compatible, native) | Pending |

## Development

```bash
git clone https://github.com/<user>/ShouldIApply.git
cd ShouldIApply

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -e ".[dev]"

pytest -q                        # tests
ruff check src tests             # style and conventions
mypy src tests                   # strict typing
```

Requires Python 3.11 or later.

## Regulatory framework

> [!NOTE]
> This is not legal advice. It is the author's reasoning, subject to error and to
> changes in the law.

[Regulation (EU) 2024/1689](https://eur-lex.europa.eu/eli/reg/2024/1689/oj)
classifies AI systems intended for candidate selection and evaluation as
high-risk (Annex III, point 4(a)).

That classification depends on the **intended purpose**. A tool a person runs
against their own profile, on their own machine, without transmitting the result
to anyone, is not intended for that purpose.

- **Art. 2(10)** — the Regulation does not cover personal non-professional use.
- **Art. 2(12)** — exclusion for systems released under free and open-source licences.
- **Annex III, 4(a)** — recruitment and candidate evaluation. Outside the declared scope.

**The line that is not crossed:** if the result leaves the user's machine, or an
organisation uses it to make decisions about other people, the classification
changes entirely.

## Licence

[GNU Affero General Public License v3.0](LICENSE).

Free software. You may use, study, modify and redistribute it. If you offer it as
a network service, you must publish your changes.

Sections 15 and 16 of the licence carry the warranty disclaimer and limitation of
liability: **the program is distributed without warranty of any kind**. Results
are indicative and may not match an employer's actual assessment. Improper use is
the responsibility of the end user.

---

<div align="center">
<sub>Personal project · <a href="docs/PROJECT-LOG.md">Full project log</a></sub>
</div>
