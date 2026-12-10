"""Targeted checks may run before the full scientific enumeration."""
import copy
import unittest
import engine
import verify

class ContractTests(unittest.TestCase):
    def case(self, trace=(), mutation="unchanged", mode="retained"):
        row = engine.make_case(trace, mutation, mode)
        yes, visible, verdicts = verify.expected(row)
        self.assertEqual(row["eligible"], yes)
        self.assertEqual(row["visible"], visible)
        self.assertEqual(row["decisions"], verdicts)
        return row

    def test_initial_positive(self):
        row = self.case()
        self.assertTrue(row["eligible"])
        self.assertTrue(row["decisions"]["generation_scope"])

    def test_wait_preserves_grant(self):
        self.assertTrue(self.case(("wait",) * 4)["eligible"])

    def test_revoke_blocks(self):
        row = self.case(("revoke",))
        self.assertFalse(row["eligible"])
        self.assertTrue(row["decisions"]["cached_receipt"])
        self.assertFalse(row["decisions"]["active_now"])

    def test_same_scope_regrant_does_not_revive(self):
        row = self.case(("revoke", "grant_same"))
        self.assertFalse(row["eligible"])
        self.assertTrue(row["decisions"]["active_now"])
        self.assertFalse(row["decisions"]["counter_scope"])

    def test_counter_aba_after_restore(self):
        row = self.case(("revoke", "restore"))
        self.assertFalse(row["eligible"])
        self.assertTrue(row["decisions"]["counter_scope"])
        self.assertFalse(row["decisions"]["generation_scope"])

    def test_scope_mutations(self):
        for mutation in engine.MUTATIONS[1:]:
            with self.subTest(mutation=mutation):
                row = self.case(mutation=mutation)
                self.assertFalse(row["eligible"])
                self.assertTrue(row["decisions"]["generation_only"])
                self.assertFalse(row["decisions"]["generation_scope"])

    def test_refresh_enables_progress(self):
        row = self.case(("revoke", "grant_same"), mode="explicit_refresh")
        self.assertTrue(row["eligible"])
        self.assertTrue(row["decisions"]["generation_scope"])

    def test_refresh_cannot_override_scope(self):
        for mutation in ("payload", "actor"):
            row = self.case(("restore",), mutation, "explicit_refresh")
            self.assertIsNone(row["visible"]["receipt"])
            self.assertFalse(any(row["decisions"].values()))

    def test_refresh_other_target_positive(self):
        row = self.case(("grant_other",), "target", "explicit_refresh")
        self.assertTrue(row["eligible"])

    def test_restore_scope_and_repeated_revoke(self):
        for trace in (("grant_other","revoke","revoke"), ("grant_other","restore","revoke"),
                      ("restore","grant_other","revoke","wait"),
                      ("restore","restore","grant_same","wait")):
            self.case(trace)

    def test_fail_closed_without_receipt(self):
        visible = self.case()["visible"]
        visible["receipt"] = None
        self.assertFalse(any(engine.decide(p, visible) for p in engine.POLICIES))

    def test_rollback_of_trusted_generation_is_outside_guarantee(self):
        row = self.case(("restore",))
        compromised = copy.deepcopy(row["visible"])
        compromised["registry"]["generation"] = "G0"
        self.assertTrue(engine.decide("generation_scope", compromised))
        self.assertFalse(row["eligible"])  # explicit trust-boundary counterexample

    def test_visible_input_has_no_oracle_or_history(self):
        self.assertEqual(set(self.case()["visible"]), {"registry", "receipt", "action"})

    def test_policy_does_not_mutate_input(self):
        visible = self.case()["visible"]
        before = copy.deepcopy(visible)
        for p in engine.POLICIES:
            engine.decide(p, visible)
        self.assertEqual(visible, before)

if __name__ == "__main__":
    unittest.main()

