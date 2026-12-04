# ZeroResearch

A central archive of non-code documents, long-form posts, independent research notes, essays, and reflections spanning technology, identity, philosophy, and general topics.

---

## Overview

This repository serves as a version-controlled archive for written work produced outside of standalone software repositories under [Z-E-7-0-7-R-O](https://github.com/Z-E-7-0-7-R-O). Its purpose is to organize long-form technical analyses, conceptual design notes, public post archives, and non-technical essays in a structured, chronological, and citable format.

Unlike the software repositories on this profile, `ZeroResearch` contains no production source code. All entries are maintained in plain Markdown to ensure portability, readable diffs, and verifiable Git commit timestamps.

---

## Repository Structure

Documents are organized by primary subject area:

```text
ZeroResearch/
├── cryptography/              # Cryptographic reviews, advisory analyses, and mathematical notes
├── ai-and-prompt-systems/     # Notes on language model behavior, orchestration methods, and security testing
├── computational-systems/     # Conceptual notes and writeups related to GPU, CUDA, and simulation work
├── identity-and-philosophy/   # Essays on identity, cognition, personal frameworks, and philosophy
├── posts/                     # Archived copies of public long-form posts (Reddit, forums, etc.)
├── assets/                    # Supporting figures, diagrams, and reference files
├── LICENSE
└── README.md
```

Additional directories may be introduced as new subject areas are added.

---

## Document Index

A chronological index of published documents in this repository:

| Date | Title | Category | File |
| :--- | :--- | :--- | :--- |
| 2026-12-04 | Forensic Cryptanalysis of the December 2026 Cryptographic Advisory (PP-26-4956) | `cryptography` | [2026-12-04-pp-26-4956-ecdlp-analysis.md](./cryptography/2026-12-04-pp-26-4956-ecdlp-analysis.md) |

*(New entries are appended to this table upon publication.)*

---

## Standards and Conventions

To keep this archive consistent and verifiable across both technical and non-technical entries, documents follow three basic conventions:

### 1. File Naming
Files use an ISO date prefix followed by a lowercase hyphenated slug:

```text
YYYY-MM-DD-short-descriptive-topic.md
```

This keeps directories ordered chronologically and allows direct reference to when an entry was authored.

### 2. Epistemic Boundaries
Technical analyses aim to distinguish explicitly between:
- **Publicly verifiable records** (e.g., published advisories, public Git commits, peer-reviewed papers, or primary statements).
- **Inferences and hypotheses** (e.g., constraint-based models or theoretical interpretations where primary source material is incomplete or non-public).

Non-technical essays under `identity-and-philosophy/` represent personal reflections and conceptual viewpoints rather than empirical claims.

### 3. Human-AI Attribution
Some documents in this archive are developed through structured human-AI analytical workflows (primarily with Google Gemini models). Where an AI model contributed to drafting, mathematical modeling, or analysis, that collaboration and the underlying framing are stated directly rather than omitted.

---

## Related Code Repositories

Software and computational implementations referenced in parts of this archive are maintained in separate repositories:

- [ZeroSenophage](https://github.com/Z-E-7-0-7-R-O/ZeroSenophage) — CUDA C++ computational framework for cellular and genomic modeling.
- [ZeroCancerReactor](https://github.com/Z-E-7-0-7-R-O/ZeroCancerReactor) — C++ framework for time-dependent cellular dynamics simulation.
- [ZeroSifter](https://github.com/Z-E-7-0-7-R-O/ZeroSifter) — C++ network telemetry analysis engine.
- [ZeroSnake](https://github.com/Z-E-7-0-7-R-O/ZeroSnake) — Concurrent Windows IOCP network scanner in C++.
- [ZeroPay](https://github.com/Z-E-7-0-7-R-O/ZeroPay) — Self-hosted cryptocurrency payment gateway in TypeScript.
- [ZeroBotForge](https://github.com/Z-E-7-0-7-R-O/ZeroBotForge) — Visual no-code Telegram bot builder in TypeScript.

---

## Usage and Citation

- Readers referencing a specific version of a document should link to its permanent Git commit URL rather than the moving `main` branch.
- Corrections, factual errata, or technical critiques on any document can be opened via the repository's [Issues](https://github.com/Z-E-7-0-7-R-O/ZeroResearch/issues) tab.
- Licensing terms for this repository are specified in the [LICENSE](./LICENSE) file.
