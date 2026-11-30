import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from smartmoney.finance import monthly_payment, loan_cost, card_cost, compare_loans
from smartmoney.credit import score
from smartmoney.tax import income_tax, estimate, personal_allowance


class TestFinance(unittest.TestCase):
    def test_payment(self):
        self.assertAlmostEqual(monthly_payment(10000, 0.06, 36), 304.22, places=2)
        self.assertAlmostEqual(monthly_payment(1200, 0.0, 12), 100.0)

    def test_fee_changes_ranking(self):
        prods = [{"name": "A", "apr": 0.059, "fee": 299}, {"name": "B", "apr": 0.064, "fee": 0}]
        self.assertEqual(compare_loans(prods, 5000, 24)[0]["name"], "B")

    def test_zero_percent_card(self):
        r = card_cost(1200, 100, 0.25, promo_months=12)
        self.assertTrue(r["cleared"])
        self.assertAlmostEqual(r["interest"], 0.0, places=6)


class TestCredit(unittest.TestCase):
    def test_worse_profile_scores_lower(self):
        good = score({"dti": 0.1, "utilisation": 0.1, "years_history": 8, "on_electoral_roll": 1})
        bad = score({"dti": 0.6, "utilisation": 0.9, "missed_12m": 3, "ccj": 1})
        self.assertGreater(good["score"], bad["score"])


class TestTax(unittest.TestCase):
    def test_basic_rate(self):
        self.assertAlmostEqual(income_tax(30000), (30000 - 12570) * 0.2)

    def test_higher_rate(self):
        self.assertAlmostEqual(income_tax(60000), 37700 * 0.2 + (60000 - 50270) * 0.4)

    def test_taper(self):
        self.assertEqual(personal_allowance(125140), 0)

    def test_ni(self):
        e = estimate(employment_income=30000)
        self.assertAlmostEqual(e["class1_ni"], (30000 - 12570) * 0.08)


if __name__ == "__main__":
    unittest.main()
