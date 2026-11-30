"""Smart Money Toolkit web app. Run: streamlit run app.py"""
import json
import pandas as pd
import streamlit as st
from smartmoney.finance import compare_loans, compare_cards, amortisation
from smartmoney.credit import score
from smartmoney.tax import estimate
from smartmoney.explain import explain

st.set_page_config(page_title="Smart Money Toolkit", page_icon="💷", layout="wide")
P = json.load(open("products.json"))
st.title("Smart Money Toolkit")
st.caption("By Srujaan Chikne · Educational tool, not financial advice. Sample products are illustrative.")
t1, t2, t3, t4 = st.tabs(["Loans", "Credit cards", "Credit health", "UK tax"])

with t1:
    a = st.number_input("Loan amount (£)", 500, 50000, 10000, 500)
    m = st.slider("Term (months)", 12, 84, 48, 12)
    res = compare_loans(P["loans"], a, m)
    if res:
        df = pd.DataFrame(res)[["name", "apr", "fee", "monthly", "total_repaid", "total_cost"]]
        st.dataframe(df.style.format({"apr": "{:.1%}", "fee": "£{:,.0f}", "monthly": "£{:,.2f}", "total_repaid": "£{:,.2f}", "total_cost": "£{:,.2f}"}), use_container_width=True)
        best = res[0]
        st.success(f"Cheapest overall: {best['name']} (total cost £{best['total_cost']:,.0f})")
        st.line_chart(pd.DataFrame(amortisation(a, best["apr"], m)).set_index("month")["balance"])
        if st.button("Explain loans"):
            st.write(explain({"amount": a, "months": m, "ranked": res}))
    else:
        st.warning("No sample loan covers that amount.")

with t2:
    b = st.number_input("Card balance (£)", 100, 30000, 3000, 100)
    p = st.number_input("Monthly payment (£)", 10, 5000, 150, 10)
    res = compare_cards(P["cards"], b, p)
    df = pd.DataFrame(res)[["name", "months", "interest", "fees", "true_cost", "cleared"]]
    st.dataframe(df.style.format({"interest": "£{:,.2f}", "fees": "£{:,.2f}", "true_cost": "£{:,.2f}"}), use_container_width=True)
    if st.button("Explain cards"):
        st.write(explain({"balance": b, "monthly_payment": p, "ranked": res}))

with t3:
    inc = st.number_input("Monthly take-home income (£)", 500, 20000, 2500, 50)
    debt = st.number_input("Monthly debt repayments (£)", 0, 10000, 400, 25)
    util = st.slider("Card utilisation (%)", 0, 100, 25) / 100
    missed = st.number_input("Missed payments in last 12 months", 0, 12, 0)
    yrs = st.slider("Years of credit history", 0, 20, 3)
    roll = st.checkbox("On the electoral roll", True)
    ccj = st.checkbox("Any CCJ", False)
    r = score({"dti": debt / inc, "utilisation": util, "missed_12m": missed, "years_history": yrs,
               "on_electoral_roll": int(roll), "ccj": int(ccj)})
    c1, c2 = st.columns(2)
    c1.metric("Illustrative score", f"{r['score']} / 999", r["band"])
    c2.metric("Estimated default probability", f"{r['pd']:.1%}")
    for tip in r["tips"]:
        st.write("• " + tip)

with t4:
    emp = st.number_input("Employment income (£/yr)", 0, 1_000_000, 35000, 500)
    se = st.number_input("Self-employed profit (£/yr)", 0, 1_000_000, 5000, 500)
    pen = st.number_input("Personal pension contributions (£/yr)", 0, 100_000, 0, 100)
    paye = st.number_input("Tax already paid via PAYE (£)", 0, 500_000, 4486, 50)
    e = estimate(emp, se, pen, paye)
    st.json(e)
    st.info(f"Estimated Self Assessment balance: £{e['balance_due_self_assessment']:,.2f}. Deadline 31 January. Check gov.uk.")
