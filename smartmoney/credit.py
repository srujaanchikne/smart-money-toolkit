"""Transparent, educational credit-risk score (logistic model with hand-set weights).

Not a real bureau score. It shows the factors UK lenders typically weigh and how each moves risk.
"""
import math

WEIGHTS = {  # positive = more risk
    "intercept": -3.0,
    "dti": 4.0,             # monthly debt payments / monthly income
    "utilisation": 2.5,     # card balances / card limits
    "missed_12m": 0.9,      # missed payments in last 12 months
    "ccj": 2.0,             # county court judgment (0/1)
    "years_history": -0.15, # length of credit history
    "on_electoral_roll": -0.6,
}


def default_probability(f):
    z = WEIGHTS["intercept"]
    z += WEIGHTS["dti"] * f.get("dti", 0)
    z += WEIGHTS["utilisation"] * f.get("utilisation", 0)
    z += WEIGHTS["missed_12m"] * f.get("missed_12m", 0)
    z += WEIGHTS["ccj"] * f.get("ccj", 0)
    z += WEIGHTS["years_history"] * min(f.get("years_history", 0), 15)
    z += WEIGHTS["on_electoral_roll"] * f.get("on_electoral_roll", 0)
    return 1 / (1 + math.exp(-z))


def score(f):
    """Map probability of default to a 0-999 style score."""
    pd = default_probability(f)
    return {"pd": pd, "score": round(999 * (1 - pd)), "band": band(pd), "tips": tips(f)}


def band(pd):
    return "Excellent" if pd < 0.03 else "Good" if pd < 0.08 else "Fair" if pd < 0.2 else "Poor"


def tips(f):
    t = []
    if f.get("utilisation", 0) > 0.3:
        t.append("Bring card utilisation below 30% of your limits.")
    if f.get("dti", 0) > 0.35:
        t.append("Debt repayments exceed 35% of income; lenders see this as stretched.")
    if f.get("missed_12m", 0):
        t.append("Set up direct debits: missed payments weigh heavily for 6 to 12 months.")
    if not f.get("on_electoral_roll", 0):
        t.append("Register on the electoral roll at your current address.")
    if f.get("years_history", 0) < 2:
        t.append("A short history limits options; keep one card open and paid in full.")
    return t
