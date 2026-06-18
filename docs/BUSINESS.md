# Business Documentation

Audience: job seekers, career advisors, recruiters, non-technical readers.

## Objective

Answer a concrete question with live data: **what skills do AI Engineer and Data Analyst roles
in Malaysia actually require** — and help someone see exactly where they stand against that
demand.

## What it delivers

1. **Skills Demand Dashboard** — skills ranked by share of job listings, per role, with an
   AI-Engineer-vs-Data-Analyst overlap view.
2. **Skill Gap Analyzer** — you tick the skills you have; it returns a demand-weighted match
   score per role, your strengths, your highest-impact gaps, and quick wins.

## Process overview

```
Live JobStreet listings → extract skills against a 157-skill taxonomy
   → rank demand per role  → (you tick your skills) → weighted gap score + recommendations
```

## Outcomes & success criteria

| Goal | Measure |
|---|---|
| Reflect real market demand | Skills ranked from live scraped listings |
| Actionable for an individual | Gap score + ranked gaps + quick wins per role |
| Zero-friction to try | Runs from a clean clone on bundled demo data |
| Trustworthy taxonomy | 157 curated skills, single source of truth |

## Scope

**In scope:** AI Engineer + Data Analyst roles, JobStreet Malaysia, skill-level demand & gap.

**Out of scope:** salary analysis, other countries/boards, full job recommendation, soft-skill
inference beyond the taxonomy.

## Value (two-birds)

Portfolio piece *and* a genuinely useful career tool — it directly informs the user's own
upskilling decisions against the market it scrapes.
