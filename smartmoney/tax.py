"""UK (England, Wales, NI) income tax and National Insurance estimator.

Rates for 2025/26, which the government has frozen through 2027/28 for income tax thresholds.
Check gov.uk before relying on figures. Scottish rates differ and are not modelled.
"""
PERSONAL_ALLOWANCE = 12_570
BASIC_LIMIT = 50_270
ADDITIONAL_THRESHOLD = 125_140
TAPER_START = 100_000
NI_PT, NI_UEL = 12_570, 50_270
CLASS1_MAIN, CLASS1_UPPER = 0.08, 0.02
CLASS4_MAIN, CLASS4_UPPER = 0.06, 0.02


def personal_allowance(income):
    if income <= TAPER_START:
        return PERSONAL_ALLOWANCE
    return max(0, PERSONAL_ALLOWANCE - (income - TAPER_START) / 2)


def income_tax(taxable_income):
    pa = personal_allowance(taxable_income)
    basic_band = BASIC_LIMIT - PERSONAL_ALLOWANCE  # 37,700
    income = max(0, taxable_income - pa)
    basic = min(income, basic_band)
    higher = min(max(0, income - basic_band), ADDITIONAL_THRESHOLD - pa - basic_band if pa else ADDITIONAL_THRESHOLD - basic_band)
    additional = max(0, income - basic - higher)
    return round(basic * 0.20 + higher * 0.40 + additional * 0.45, 2)


def _ni(earnings, main, upper):
    return round(max(0, min(earnings, NI_UEL) - NI_PT) * main + max(0, earnings - NI_UEL) * upper, 2)


def estimate(employment_income=0.0, self_employed_profit=0.0, pension_contrib=0.0, tax_paid_paye=0.0):
    total = employment_income + self_employed_profit - pension_contrib
    it = income_tax(total)
    c1 = _ni(employment_income, CLASS1_MAIN, CLASS1_UPPER)
    c4 = _ni(self_employed_profit, CLASS4_MAIN, CLASS4_UPPER)
    return {"taxable_income": total, "personal_allowance": personal_allowance(total), "income_tax": it,
            "class1_ni": c1, "class4_ni": c4, "total_tax_ni": round(it + c1 + c4, 2),
            "balance_due_self_assessment": round(it + c4 - tax_paid_paye, 2),
            "take_home": round(employment_income + self_employed_profit - it - c1 - c4, 2)}
