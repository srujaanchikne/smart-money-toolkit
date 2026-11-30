"""Loan and credit card cost maths (pure Python)."""


def monthly_payment(principal, apr, months):
    """Level monthly repayment for an amortising loan. apr as decimal (0.069 = 6.9%)."""
    r = apr / 12
    if r == 0:
        return principal / months
    return principal * r / (1 - (1 + r) ** -months)


def amortisation(principal, apr, months):
    pay, bal, r, rows = monthly_payment(principal, apr, months), principal, apr / 12, []
    for m in range(1, months + 1):
        interest = bal * r
        bal = max(bal + interest - pay, 0.0)
        rows.append({"month": m, "payment": pay, "interest": interest, "principal": pay - interest, "balance": bal})
    return rows


def loan_cost(principal, apr, months, fee=0.0):
    pay = monthly_payment(principal, apr, months)
    total = pay * months + fee
    return {"monthly": pay, "total_repaid": total, "total_cost": total - principal}


def card_cost(balance, monthly_pay, purchase_apr, promo_months=0, promo_apr=0.0, transfer_fee_pct=0.0, max_months=600):
    """Simulate paying off a card balance with a fixed monthly payment, including a 0% / promo period."""
    bal = balance * (1 + transfer_fee_pct)
    fee = balance * transfer_fee_pct
    paid = interest_total = 0.0
    for m in range(1, max_months + 1):
        rate = (promo_apr if m <= promo_months else purchase_apr) / 12
        interest = bal * rate
        interest_total += interest
        bal += interest
        pay = min(monthly_pay, bal)
        bal -= pay
        paid += pay
        if bal <= 0.005:
            return {"months": m, "total_paid": paid, "interest": interest_total, "fees": fee, "cleared": True}
    return {"months": max_months, "total_paid": paid, "interest": interest_total, "fees": fee, "cleared": False}


def compare_loans(products, principal, months):
    out = []
    for p in products:
        if p.get("min", 0) <= principal <= p.get("max", 10**9):
            c = loan_cost(principal, p["apr"], months, p.get("fee", 0))
            out.append({**p, **c})
    return sorted(out, key=lambda x: x["total_cost"])


def compare_cards(cards, balance, monthly_pay):
    out = []
    for c in cards:
        r = card_cost(balance, monthly_pay, c["apr"], c.get("promo_months", 0), c.get("promo_apr", 0.0), c.get("transfer_fee_pct", 0.0))
        out.append({**c, **r, "true_cost": r["interest"] + r["fees"]})
    return sorted(out, key=lambda x: (not x["cleared"], x["true_cost"]))
