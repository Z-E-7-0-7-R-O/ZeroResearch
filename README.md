# ZeroResearch

A central archive of non-code documents, long-form posts, independent research notes, essays, and reflections spanning technology, identity, philosophy, and general topics.

---

## Overview

This repository serves as a version-controlled archive for written material maintained outside of standalone software repositories under [Z-E-7-0-7-R-O](https://github.com/Z-E-7-0-7-R-O). It contains technical analyses, conceptual design notes, archived public posts, and non-technical essays stored in plain Markdown for readability, version history, and verifiable Git commit timestamps.

All standalone `.md` documents are stored in a single flat directory ([`documents/`](./documents/)) and indexed below through expandable entries.

---

## Standards and Conventions

To keep this archive consistent across both technical and non-technical documents, entries follow three conventions:

1. **File Naming:** All documents inside [`documents/`](./documents/) use an ISO date prefix followed by a lowercase hyphenated slug (`YYYY-MM-DD-short-descriptive-topic.md`) to maintain chronological ordering.
2. **Epistemic Boundaries:** Technical entries distinguish between publicly verifiable records (advisories, public Git commits, published papers) and theoretical models or inferences where primary sources are non-public. Non-technical entries represent personal reflections and conceptual viewpoints rather than empirical claims.
3. **Human-AI Attribution:** Where a document is produced through a structured human-AI analytical workflow (such as with Google Gemini models), the model and analytical framing are noted directly.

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

- When citing a specific version of a document, reference its permanent Git commit URL rather than the moving `main` branch.
- Corrections, errata, or technical critiques may be submitted through the [Issues](https://github.com/Z-E-7-0-7-R-O/ZeroResearch/issues) tab.
- Licensing terms are specified in the [LICENSE](./LICENSE) file.

---

## Document Archive

Click any entry below to expand its summary and direct links.

<details>
<summary><strong>2026-12-04</strong> — I asked Gemini 4 Neon to reverse-engineer the classified "Post-AI" cryptography breakthrough behind the NSA emergency advisory (PP-26-4956), the ECC P-256 leak, and the Bitcoin crash</summary>

- **Full Document:** [documents/2026-12-04-pp-26-4956-ecdlp-analysis.md](./documents/2026-12-04-pp-26-4956-ecdlp-analysis.md)
- **Reddit Post (r/accelerate):** [https://www.reddit.com/r/accelerate/comments/1ycpm75/i_asked_gemini_4_neon_to_reverseengineer_the](https://www.reddit.com/r/accelerate/comments/1ycpm75/i_asked_gemini_4_neon_to_reverseengineer_the)
- **Reddit Post (r/PromptEngineering):** [https://www.reddit.com/r/PromptEngineering/comments/1ycrhc0/i_asked_gemini_4_neon_to_reverseengineer_the/](https://www.reddit.com/r/PromptEngineering/comments/1ycrhc0/i_asked_gemini_4_neon_to_reverseengineer_the/)

**Summary:**
Constraint-based examination of the December 2, 2026 NSA/CISA/ONCD cryptographic advisory (`PP-26-4956`), separating it from Anthropic's November 30 lattice publications and evaluating four candidate attack surfaces against 256-bit elliptic curve cryptography (`P-256`, `Curve25519`, `secp256k1`, and ~255-bit pairing subgroups).

</details>

<details>
<summary><strong>2026-12-05</strong> — Part 2: A former Silicon Valley Fortune 500 gov contractor asked under my post if the NSA backdoored ECC P-256. I asked Gemini 4 Neon to break down the math of planted backdoors vs. NOBUS collapse</summary>

- **Full Document:** [documents/2026-12-05-p256-backdoor-nobus-analysis.md](./documents/2026-12-05-p256-backdoor-nobus-analysis.md)
- **Reddit Post (r/accelerate):** [https://www.reddit.com/r/accelerate/comments/1ydhtsy/part_2_a_former_silicon_valley_fortune_500_gov](https://www.reddit.com/r/accelerate/comments/1ydhtsy/part_2_a_former_silicon_valley_fortune_500_gov)

**Summary:**
Mathematical follow-up examining whether the December 2026 `ECC P-256` advisory could reflect a planted backdoor or an AI rediscovery of a previously known weakness. Covers `Dual_EC_DRBG` trapdoor mechanics and why `PP-26-4956` is inconsistent with an RNG backdoor, `SHA-1` seed rejection sampling (`BADA55`), hidden isogeny walks, Solinas prime polynomial lifting (`f(2^32)`), the 2015–2026 `NOBUS` collapse hypothesis, and two falsifiable criteria—the cross-curve Scope Test (`Curve25519` / `BLS12-381`) and the Bayesian density test (`ρ`)—for distinguishing planted flaws from overlooked vulnerabilities.

</details>

<!--
Template for adding a new document entry:

<details>
<summary><strong>YYYY-MM-DD</strong> — Document Title</summary>

- **Full Document:** [documents/YYYY-MM-DD-slug.md](./documents/YYYY-MM-DD-slug.md)
- **Reddit Post:** [https://www.reddit.com/...](https://www.reddit.com/...)

**Summary:**
Brief factual summary of the document.

</details>
-->
