# Smart Money Toolkit

A personal finance web app for UK consumers: compare loans and credit cards on their **true cost**, see how lenders judge **credit risk**, and estimate **UK income tax and National Insurance** for Self Assessment, with an optional AI (Gemini) explainer in plain English.

Built by **Srujaan Chikne** (MSc Investment Finance & Risk, University of Kent).

## Features
- **Loan comparator**: monthly payment, total repaid and total cost including fees, ranked cheapest first, with an amortisation chart.
- **Credit card comparator**: simulates paying off a balance with 0% promotional periods, balance-transfer fees and standard APR.
- **Credit health**: a transparent logistic credit-risk model (debt-to-income, utilisation, missed payments, CCJs, history, electoral roll) giving a probability of default, a 0-999 score and improvement tips.
- **UK tax estimator**: income tax with personal-allowance taper, Class 1 and Class 4 NI, Self Assessment balance and take-home pay (England, Wales, NI).
- **AI explainer**: Gemini summarises results; prompts restrict it to the computed numbers.

## Quick start
```bash
pip install -r requirements.txt
export GEMINI_API_KEY=your_key   # optional
streamlit run app.py
python -m unittest discover tests
```

## Structure
```
smartmoney/finance.py   loan & card maths
smartmoney/credit.py    credit-risk scoring model
smartmoney/tax.py       UK income tax & NI
smartmoney/explain.py   AI explainer
app.py                  Streamlit web app
products.json           illustrative sample products
```

## Roadmap
- Live product rates from public comparison data
- Mortgage affordability and overpayment calculator
- Scotland tax bands

## Disclaimer
Educational tool only, not financial advice. Sample products are illustrative, not real offers. Tax rates are based on 2025/26 thresholds; check gov.uk.
