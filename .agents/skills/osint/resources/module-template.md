# OSINT Family Module Template (Extension Blueprint)

Use this template when adding a new mutually-exclusive OSINT family under
`.agents/skills/osint/references/<family-name>.md` (for example:
`organizations.md`, `archives-historical.md`, `financial-crypto.md`,
`transport-telemetry.md`, or `regional-registries.md`).

> **Authoring rules:**
> - Keep methodology **source-neutral**; name open protocols/registries/tools
>   as examples, never hard single-vendor dependencies.
> - Keep files concise and operational (target 120–220 lines).
> - Never duplicate core epistemic definitions — link to
>   `epistemics-and-verification.md` instead.
> - After creating a module, add exactly one routing row in `SKILL.md` and
>   update `pivot-and-workflows.md` with its cross-domain pivot edges.

---

```markdown
# <Family Name> Module (Archetype: <Structural | Identity | Visual/Contextual | Hybrid>)

Load this module when the seed or pivot involves <exact trigger list>.

---

## 1. Seed Triggers and Core Questions

**Typical seeds:** <concrete input formats and identifiers>

**Core questions answered:**
- <Question 1>
- <Question 2>
- <Question 3>

---

## 2. Passive Collection and Analysis Sequence

### Step 1 — <Highest-Signal Authoritative / Primary Check (A1/A2)>
- <Concrete passive steps, summary-first rule for large inventories>

### Step 2 — <Secondary / Enrichment / Historical Check (A2/A3/A4)>
- <Concrete steps>

### Step 3 — <Correlation / Verification Check>
- <How to verify findings independently before elevating confidence>

---

## 3. High-Value Pivot Outputs

| Observed Fact in `<family>` | Pivot Target | Next Module |
| :--- | :--- | :--- |
| <Fact 1> | <Derived lead> | <Target module link> |
| <Fact 2> | <Derived lead> | <Target module link> |

---

## 4. Common Traps and False Positives

- **<Trap 1>:** <Why it misleads and how to avoid it>
- **<Trap 2>:** <Why it misleads and how to avoid it>
- **<Trap 3>:** <Why it misleads and how to avoid it>

---

## 5. Access-Wall and Dead-End Fallbacks

- **<Blocker 1 (e.g., paywall/redaction/login wall)>:** <Lawful passive fallback pivots>
- **<Blocker 2 (e.g., noisy/empty search)>:** <Alternative angle or pivot>

---

## 6. Verification Checklist

Before finalizing findings in this family:
- [ ] <Key epistemic/authority check>
- [ ] <Key false-positive/collision check>
- [ ] <Key coverage/unknown check>
```
