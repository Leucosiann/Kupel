# OSINT Investigation Report Template

Use this compact template for multi-hop or broad investigations. For single,
focused questions, a shorter inline summary using the same epistemic labels
(`Observed` / `Derived` / `Inferred` / `Unknown`) and `[E#]` citations is fine.

---

```markdown
# Investigation Summary: <Target / Question>

- **Date (UTC):** YYYY-MM-DD
- **Seed(s):** <Verbatim input(s)>
- **Scope & Operational Mode:** Passive open-source only / <stated bounds>

## 1. Question Checklist & Status

| # | Question | Status | Short Answer & Epistemic Basis |
| :-: | :--- | :--- | :--- |
| 1 | <Question 1> | Answered / Partial / Unresolved | <Concise finding + `[E1][E2]`> |
| 2 | <Question 2> | Answered / Partial / Unresolved | <Concise finding + `[E3]`> |

## 2. Verified Findings (Observed & Derived)

- **<Finding title>** (`Observed` / `Derived`, Authority `A1`–`A4 (mirroring A1)`): <Exact factual statement citing `[E#]`>.
- ...

## 3. Analytical Conclusions & Entity/Pivot Links (Inferred / Resolved)

- **<Conclusion>** (`Inferred` — *Probable* / *Candidate*): <Reasoning tying `[E#]` + `[E#]`; note any counter-evidence checked>.
- *(Optional for multi-entity tasks — include a compact **Entity Resolution Matrix** table with columns: Target Entity | Tie Strength Tier | Supporting `[E#]` | Contradiction Check | Verdict (`Confirmed Same Entity` / `Confirmed Related Entities` / `Probable` / `Unresolved` / `Confirmed Distinct`) — and a **Blocker / Fallback Matrix** when multiple access walls occur.)*

## 4. Evidence Ledger

*(Tip: Group parallel probes to the same source, e.g., multi-timestamp Wayback checks or batch DNS record queries, into a single row to keep long ledgers readable.)*

| ID | Source / Query (Verbatim) | Observed (UTC) | Authority | Coverage | Key Observation |
| :-: | :--- | :---: | :---: | :--- | :--- |
| `E1` | <URL, command, or query> | YYYY-MM-DD | `A1` | Complete | <Brief literal fact> |
| `E2` | <URL, command, or query> | YYYY-MM-DD | `A2` | Partial | <Brief literal fact> |
| `E3` | <URL, command, or query> | YYYY-MM-DD | `A4` | Blocked (login wall) | <What was blocked> |

## 5. Unknowns, Blockers, and Contradictions

- **Unknown / Blocker:** <What could not be established and why (`Blocked`, `Partial`, `Not Checked`, or ambiguous collision)>
- **Contradiction (if any):** `[E#]` states X vs. `[E#]` states Y — <reason unresolved or temporal explanation>

## 6. Recommended Next Probes (Optional)

- <Highest-value lawful next step if deeper scope or authorized access is granted>
```
