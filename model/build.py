"""Rebuild every dataset in ../data from the inputs below.

Run:  python3 model/build.py
No third-party packages are needed. All inputs come from the official
sources listed in data/sources.csv (ids S1 to S14).
"""
import csv, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "data")

# ---------------------------------------------------------------- inputs
SEATS_NOW = 543
SEATS_NEW = 824                 # S1: each state's seats +50% at next delimitation
MPLADS = 5.0                    # Rs crore per MP per year, S3
RELEASE_RATE = 0.87             # average release 2014-15 to 2024-25, S13
LS_TOTAL = 1009.00              # Rs crore, Lok Sabha BE 2026-27, S2
LS_MEMBERS = 416.45             # Rs crore, Members line BE 2026-27, S2
SECRETARIAT = 586.03            # Rs crore, Secretariat incl. Sansad TV, S2
PENSION_BASE = 31000            # Rs per month, s.8A, S11/S12
PENSION_STEP = 2500             # Rs per month per year served beyond 5, S11/S12
CII_STEP = 348 / 280 - 1        # last statutory five-yearly revision (24.3%), S4/S11
FIRST_REVISION_YEAR = 2         # 1 April 2028 is year index 2 when 2026-27 is year 0
DISCOUNT = 0.07                 # present-value rate (assumption)
PENSION_YEARS = [10, 20, 30]    # years on pension (assumption; law sets amount, not duration)
LOCAL_BODY_GRANTS = 791493      # Rs crore, 16th Finance Commission 2026-31, S6
UNION_SPENDING = 5347315        # Rs crore, BE 2026-27, S5
POPULATION_2011 = 1210.9e6      # S8

INPUTS = [
    ("seats_now", SEATS_NOW, "seats", "S1", "Current Lok Sabha strength"),
    ("seats_after_delimitation", SEATS_NEW, "seats", "S1", "Each state's seats up 50%; cap 850"),
    ("mplads_per_mp", MPLADS, "Rs crore/year", "S3", "Unchanged since 2011-12; continued to 2030-31"),
    ("mplads_release_rate", RELEASE_RATE, "share", "S13", "Average release 2014-15 to 2024-25"),
    ("lok_sabha_budget", LS_TOTAL, "Rs crore", "S2", "Demand No. 81, BE 2026-27"),
    ("lok_sabha_members_line", LS_MEMBERS, "Rs crore", "S2", "Salaries, allowances, travel of members"),
    ("lok_sabha_secretariat", SECRETARIAT, "Rs crore", "S2", "Secretariat incl. Sansad TV"),
    ("cost_per_mp_members_line", round(LS_MEMBERS / SEATS_NOW, 4), "Rs crore/year", "S2", "Lower-bound cost basis"),
    ("cost_per_seat_whole_ls", round(LS_TOTAL / SEATS_NOW, 4), "Rs crore/year", "S2", "Upper-bound cost basis"),
    ("pension_base", PENSION_BASE, "Rs/month", "S11;S12", "s.8A minimum pension"),
    ("pension_increment", PENSION_STEP, "Rs/month per year beyond 5", "S11;S12", "s.8A"),
    ("cii_step_default", round(CII_STEP, 4), "share per 5 years", "S4;S11", "348/280, last statutory revision"),
    ("first_revision", "2028-04-01", "date", "S11", "Next five-yearly revision under s.3(2)/8A(1A)"),
    ("discount_rate", DISCOUNT, "share per year", "assumption", "Present-value option only"),
    ("local_body_grants_2026_31", LOCAL_BODY_GRANTS, "Rs crore", "S6", "16th Finance Commission"),
    ("union_expenditure_2026_27", UNION_SPENDING, "Rs crore", "S5", "PRS budget analysis"),
    ("population_census_2011", int(POPULATION_2011), "persons", "S8", ""),
]

SOURCES = [
    ("S1", "The Constitution (132nd Amendment) Bill, 2026", "PRS Legislative Research", "2026", "https://prsindia.org/billtrack/the-constitution-132nd-amendment-bill-2026"),
    ("S2", "Expenditure Budget, Demand No. 81: Lok Sabha", "Ministry of Finance", "BE 2026-27", "https://www.indiabudget.gov.in/doc/eb/sbe81.pdf"),
    ("S3", "Lok Sabha Unstarred Question No. 484 (MPLADS)", "Lok Sabha / MoSPI", "22 Jul 2026", "https://sansad.in/getFile/lsapps/loksabhaquestions/annex/188/AU484_XMOGnF.pdf"),
    ("S4", "Cost Inflation Index", "Central Board of Direct Taxes", "2001-02 to 2026-27", "https://www.incometaxindia.gov.in/w/cost-inflation-index-3"),
    ("S5", "Union Budget 2026-27 Analysis", "PRS Legislative Research", "2026-27", "https://prsindia.org/budgets/parliament/union-budget-2026-27-analysis"),
    ("S6", "Report Summary: 16th Finance Commission", "PRS Legislative Research", "2026-31", "https://prsindia.org/policy/report-summaries/report-of-the-16th-finance-commission-for-2026-31"),
    ("S7", "Vital Stats: Functioning of the 17th Lok Sabha", "PRS Legislative Research", "2019-24", "https://prsindia.org/parliamenttrack/vital-stats/functioning-of-the-17th-lok-sabha"),
    ("S8", "Population, Census 2011", "National Portal of India", "2011", "https://knowindia.india.gov.in/profile/population.php"),
    ("S9", "New India Samachar, 16-30 June 2023, p.20", "Press Information Bureau", "2023", "https://newindiasamachar.pib.gov.in/WriteReadData/flipbook/2023/Jun/2nd/English/files/basic-html/page20.html"),
    ("S10", "Lok Sabha Unstarred Question No. 1895 (DISHA)", "Lok Sabha / Ministry of Rural Development", "11 Mar 2025", "https://eparlib.sansad.in/bitstream/123456789/3012340/1/AU1895_wUyqDE.pdf"),
    ("S11", "Salary, Allowances and Pension of Members of Parliament Act, 1954", "Ministry of Parliamentary Affairs", "as amended", "https://www.mpa.gov.in/sites/default/files/MSAACT_0.pdf"),
    ("S12", "Govt increases salaries, allowances and pensions of MPs", "DD News (Prasar Bharati)", "Mar 2025", "https://ddnews.gov.in/en/govt-increases-salaries-allowances-and-pensions-of-mps/"),
    ("S13", "Lok Sabha Unstarred Questions No. 4517, 730, 2377 (MPLADS releases)", "Lok Sabha / MoSPI", "2018-2025", "https://eparlib.sansad.in/bitstream/123456789/2996263/1/AU4517_XZoTZM.pdf"),
    ("S14", "MPLADS Annual Report 2016-17", "MoSPI", "1993-94 to 2016-17", "https://mplads.gov.in/mplads/uploadedfiles/MPLADSAnnualReport2016-2017_284.pdf"),
]

# ---------------------------------------------------------- annual series
# CII: 2001-02 = 100 series (S4); before 2001-02 the old 1981-82 series is
# chained at 2001-02 (old 426 = new 100); 1998-99 and 1999-00 interpolated.
CII_NEW = {2001:100,2002:105,2003:109,2004:113,2005:117,2006:122,2007:129,2008:137,2009:148,2010:167,2011:184,2012:200,2013:220,2014:240,2015:254,2016:264,2017:272,2018:280,2019:289,2020:301,2021:317,2022:331,2023:348,2024:363,2025:376,2026:384}
CII_OLD = {1993:244,1994:259,1995:281,1996:305,1997:331,2000:406,2001:426}
r = (406 / 331) ** (1 / 3); CII_OLD[1998] = 331 * r; CII_OLD[1999] = 331 * r * r
RELEASES = {1993:37.80,1994:771.00,1995:763.00,1996:778.00,1997:488.00,1998:789.50,1999:1390.50,2000:2080.00,2001:1800.00,2002:1600.00,2003:1682.00,2004:1310.00,2005:1433.90,2006:1451.50,2007:1470.55,2008:1580.00,2009:1531.50,2010:1533.32,2011:2507.68,2012:3722.00,2013:3937.00,2014:3350.00,2015:3502.00,2016:3499.50,2017:3504.00,2018:3949.50,2019:3640.00,2020:1108.15,2021:1732.12,2022:2566.96,2023:6817.47,2024:4093.00}

def cii(y):
    return (CII_NEW[y], "official") if y >= 2001 else (CII_OLD[y] / 4.26, "interpolated" if y in (1998, 1999) else "official, old series chained")

def entitlement(y):
    if y == 2020: return 0.0          # suspended (Covid-19), S13
    if y == 2021: return 2.0          # partial restoration, S13
    return 0.05 if y == 1993 else 1.0 if y <= 1997 else 2.0 if y <= 2010 else 5.0

def salary(y):                        # Rs per month, S11/S12
    if y < 2006: return None
    if y == 2020: return 70000        # 30% cut 2020-22, S11
    return 16000 if y <= 2008 else 50000 if y <= 2017 else 100000 if y <= 2022 else 124000

def pension(y):
    if y < 2006: return None
    return 8000 if y <= 2008 else 20000 if y <= 2017 else 25000 if y <= 2022 else 31000

def write(name, header, rows):
    with open(os.path.join(OUT, name), "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)

def annual_series():
    base26, base11 = cii(2026)[0], cii(2011)[0]
    rows = []
    for y in range(1993, 2027):
        c, flag = cii(y)
        e, s, p = entitlement(y), salary(y), pension(y)
        rows.append([f"{y}-{str(y + 1)[2:]}", round(c, 1), flag, e, round(e * base26 / c, 3),
                     round(100 * (e / c) / (5 / base11), 1) if y >= 2011 else "",
                     RELEASES.get(y, ""), round(RELEASES[y] * base26 / c, 1) if y in RELEASES else "",
                     s if s else "", round(100 * (s / c) / (50000 / base11), 1) if s and y >= 2011 else "",
                     p if p else "", round(p * base26 / c) if p else ""])
    write("annual_series.csv",
          ["fiscal_year", "cii", "cii_flag", "mplads_entitlement_cr", "mplads_entitlement_real_2026_27_cr",
           "mplads_real_index_2011_12_100", "mplads_released_total_cr", "mplads_released_real_2026_27_cr",
           "mp_salary_rs_month", "mp_salary_real_index_2011_12_100", "mp_pension_min_rs_month", "mp_pension_real_2026_27_rs"], rows)

# ----------------------------------------------------------- lifetime model
BASES = {"members_line": LS_MEMBERS / SEATS_NOW, "whole_lok_sabha": LS_TOTAL / SEATS_NOW}
VALUATIONS = ("nominal", "constant_2026_27", "present_value_7pct")

def lifetime(terms, basis, valuation, pension_years=20, g=CII_STEP, housing=0.0):
    """Cost of one MP seat over `terms` five-year terms plus `pension_years`,
    against cumulative MPLADS. Year 0 = 2026-27. Returns Rs crore."""
    cost_yr = BASES[basis] + housing
    pen_yr = (PENSION_BASE + PENSION_STEP * (5 * terms - 5)) * 12 / 1e7
    office = pens = mplads = indexed = 0.0
    for y in range(5 * terms + pension_years):
        step = (1 + g) ** math.floor((y + 5 - FIRST_REVISION_YEAR) / 5)   # revisions in years 2, 7, 12 ...
        d = {"nominal": 1, "constant_2026_27": (1 + g) ** (y / 5), "present_value_7pct": (1 + DISCOUNT) ** y}[valuation]
        if y < 5 * terms:
            office += cost_yr * step / d; mplads += MPLADS / d; indexed += MPLADS * step / d
        else:
            pens += pen_yr * step / d
    total = office + pens
    return dict(office=office, pension=pens, total=total, mplads=mplads, released=mplads * RELEASE_RATE,
                indexed=indexed, ratio=total / mplads, ratio_released=total / (mplads * RELEASE_RATE),
                ratio_indexed=total / indexed)

def lifetime_table():
    rows = []
    for b in BASES:
        for v in VALUATIONS:
            for n in PENSION_YEARS:
                for t in range(1, 7):
                    r = lifetime(t, b, v, n)
                    rows.append([b, v, n, t] + [round(r[k], 2) for k in ("office", "pension", "total", "mplads", "released", "indexed")]
                                + [round(r[k], 3) for k in ("ratio", "ratio_released", "ratio_indexed")])
    write("lifetime_model.csv", ["cost_basis", "valuation", "pension_years", "terms", "cost_in_office_cr", "pension_cr",
                                 "lifetime_cost_cr", "mplads_entitled_cr", "mplads_released_cr", "mplads_if_indexed_cr",
                                 "cost_per_rupee_entitled", "cost_per_rupee_released", "cost_per_rupee_if_indexed"], rows)

def sensitivity():
    base = dict(terms=6, basis="whole_lok_sabha", valuation="nominal", pension_years=20, g=CII_STEP)
    cases = [("Base case", {})]
    cases += [(f"Valuation: {v}", {"valuation": v}) for v in VALUATIONS[1:]]
    cases += [("Cost basis: Members line only", {"basis": "members_line"})]
    cases += [(f"Members line, {v}", {"basis": "members_line", "valuation": v}) for v in VALUATIONS[1:]]
    cases += [(f"Pension years: {n}", {"pension_years": n}) for n in (10, 30)]
    cases += [(f"CII step: {s}%", {"g": s / 100}) for s in (0, 15, 30)]
    cases += [(f"Terms: {t}", {"terms": t}) for t in (1, 3)]
    rows = []
    for label, change in cases:
        p = {**base, **change}
        r = lifetime(p["terms"], p["basis"], p["valuation"], p["pension_years"], p["g"])
        rows.append([label, round(r["ratio"], 3), round(r["ratio_released"], 3), round(r["ratio_indexed"], 3)])
    write("sensitivity.csv", ["case", "cost_per_rupee_entitled", "cost_per_rupee_released", "cost_per_rupee_if_indexed"], rows)
    return rows

def expansion():
    rows = []
    for seats in (600, 650, 700, 750, 800, SEATS_NEW, 850):
        add = seats - SEATS_NOW
        for b, c in BASES.items():
            run, new = add * c, add * MPLADS
            rows.append([seats, add, b, round(run, 1), round(new, 1), round(run / new, 3),
                         round(add * PENSION_BASE * 12 / 1e7, 2), round(MPLADS + (run + new) / SEATS_NOW, 2),
                         round(POPULATION_2011 / seats / 1e5, 1)])
    write("expansion.csv", ["seats", "added_seats", "cost_basis", "running_cost_cr_yr", "added_mplads_cr_yr",
                            "running_cost_per_rupee_mplads", "min_pension_cohort_cr_yr", "alt_mplads_per_existing_mp_cr",
                            "population_per_mp_lakh"], rows)

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    write("inputs.csv", ["parameter", "value", "unit", "source_id", "note"], INPUTS)
    write("sources.csv", ["id", "dataset", "issuing_body", "period", "url"], SOURCES)
    annual_series(); lifetime_table(); expansion()
    for row in sensitivity(): print(row)
    for v in VALUATIONS:
        for b in BASES:
            r = lifetime(6, b, v)
            print(f"6 terms, {b}, {v}: {r['ratio']:.3f} per rupee entitled, {r['ratio_released']:.3f} released")
    print("Annual 2026-27:", {b: round(c / MPLADS, 3) for b, c in BASES.items()})
