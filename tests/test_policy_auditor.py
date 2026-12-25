import unittest
from app.policy_auditor import audit

class TestSecurityPolicy(unittest.TestCase):

    def setUp(self):
        self.policy = {
            "debug": False,
            "tls_enabled": True,
            "authentication": True
        }

    def test_secure_config(self):
        self.assertEqual(
            audit(self.policy.copy(), self.policy), []
        )

    def test_debug_enabled(self):
        config = self.policy.copy()
        config["debug"] = True
        self.assertEqual(
            len(audit(config, self.policy)), 1
        )

    def test_tls_disabled(self):
        config = self.policy.copy()
        config["tls_enabled"] = False
        self.assertEqual(
            len(audit(config, self.policy)), 1
        )

    def test_auth_disabled(self):
        config = self.policy.copy()
        config["authentication"] = False
        self.assertEqual(
            len(audit(config, self.policy)), 1
        )

    def test_missing_controls(self):
        self.assertEqual(
            len(audit({}, self.policy)), 3
        )

    def test_invalid_config(self):
        with self.assertRaises(ValueError):
            audit([], self.policy)

    def test_invalid_policy(self):
        with self.assertRaises(ValueError):
            audit({}, {})

if __name__ == "__main__":
    unittest.main()
