# Paying for representatives, not for what they can do

Policy analysis, December 2026. Author: Anu Raj Rana

## Research question

When the Indian state funds its MPs, does it prioritise the number and upkeep of representatives over their capacity to deliver development to their constituents?

The analysis answers four sub-questions, each matched to one part of the dashboard in `index.html`:

1. How much development money does an MP control? (MPLADS against other public money spent in a constituency)
2. What does it cost to keep an MP, compared with that amount? (lifetime cost of a seat against the MPLADS it carries)
3. Why has the gap narrowed since 2011? (MP pay indexed to inflation by statute since 2018; MPLADS fixed in cash since 2011-12)
4. What does the Lok Sabha expansion add to each side, and what else could the same money buy?

The comparison matters for what it reveals about allocation. Both quantities are decided at the Union level, MP pay by Act of Parliament and MPLADS by the Union government. The cost of maintaining members is protected against inflation by law, while the only budget an MP directs personally is not. The Constitution (132nd Amendment) Bill, 2026 adds about 281 seats on the same terms.

## Key result

Over six terms and 20 years of pension, one Lok Sabha seat costs the public about ₹131 crore, against ₹150 crore of MPLADS its member can direct: 88% of the fund in nominal terms, or 71% after adjusting for inflation (whole Lok Sabha budget per seat). In 2026-27 alone the figure is 37% (₹1.86 crore against ₹5 crore). It rises over a career because MP pay and pension are revised every five years in line with the Cost Inflation Index by statute, while MPLADS has been fixed at ₹5 crore since 2011-12. On the narrower Members line the six-term figure is 31% to 41%. If MPLADS were indexed like pay, the base case would be 41% rather than 88%.

## Methodology in brief

The analysis compares two official figures over an MP's career: what the Lok Sabha spends per seat, from the 2026-27 Union Budget, and the ₹5 crore a year each MP can allocate under MPLADS. Pay and pension are projected using the rule in the MPs' Salary Act, which revises them every five years in line with the Cost Inflation Index, while MPLADS is held at ₹5 crore as current policy provides. Pension is calculated under Section 8A for 20 years after the member leaves office. Results are reported in nominal, constant and present-value terms, and for a narrow and a broad definition of cost. All inputs come from Union Budget documents, Lok Sabha answers, the CBDT and PRS Legislative Research.

## Method

Year t = 0 is 2026-27. Amounts are in ₹ crore.

1. Cost per seat, c: Members line 416.45 / 543 = 0.767 (narrow), or whole Lok Sabha budget 1,009 / 543 = 1.858 (broad). Source S2.
2. Indexation: C(t) = c × (1 + g)^floor((t + 3) / 5), with g = 348 / 280 − 1 = 24.3%, the last statutory revision. The first revision falls on 1 April 2028 (t = 2). Sources S4, S11.
3. Pension after T terms: 31,000 + 2,500 × (5T − 5) rupees a month (Section 8A), paid for N years (default 20) and revised with the same step. Sources S11, S12.
4. MPLADS: 5 in each year in office, not indexed (S3). Comparators: released at 87% (S13), and a counterfactual indexed like pay.
5. Valuation: nominal; constant 2026-27 rupees, deflating by (1 + g)^(t / 5); present value at 7% a year.
6. Ratio: R = (cost in office + pension) / MPLADS, reported as a percentage.
7. Historical series: deflated by the CBDT Cost Inflation Index (2001-02 = 100). Years before 2001-02 chain the old series at 2001-02 (426 = 100); 1998-99 and 1999-00 are interpolated and flagged.
8. Expansion to S seats: running cost (S − 543) × c, added MPLADS (S − 543) × 5.

Housing, security and Secretariat growth beyond the per-seat average are excluded because no official estimates exist. The dashboard offers housing as a labelled estimate, off by default.

## Data files

| File | Contents |
|---|---|
| `data/inputs.csv` | Every model input with unit and source ID |
| `data/sources.csv` | Source register: dataset, issuing body, period, URL |
| `data/annual_series.csv` | 1993-94 to 2026-27: CII, MPLADS entitlement and releases (nominal and real), MP salary and pension, real indices |
| `data/lifetime_model.csv` | Lifetime cost and ratios for 1 to 6 terms, both cost bases, three valuations and 10, 20 or 30 pension years |
| `data/sensitivity.csv` | Six-term ratio with one assumption changed at a time |
| `data/expansion.csv` | Annual cost of expansion at selected seat numbers |

## Reproduce

```
python3 model/build.py
```

No third-party packages are needed. The script rewrites every file in `data/` and prints the headline ratios.

## Sources

Official government data and PRS Legislative Research only. See `data/sources.csv` or section 3 of the analysis.

## Viewing

Open `index.html` in a browser; it loads Chart.js 4.4.1 from cdnjs. To publish with GitHub Pages, go to Settings, then Pages, and deploy from the `main` branch, root folder.
