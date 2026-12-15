import unittest

from support_eval.triage import triage_ticket


class TestSupportEval(unittest.TestCase):
    def test_triage_routes_outages_to_p1_and_billing_to_p2(self):
        p1 = triage_ticket("Checkout down", "Getting 500 errors across storefront")
        self.assertEqual(p1["severity"], "P1")
        self.assertEqual(p1["tier"], "L2_ESCALATION")

        p2 = triage_ticket("Webhook question", "Invoice webhook retrying")
        self.assertEqual(p2["severity"], "P2")


if __name__ == "__main__":
    unittest.main()
