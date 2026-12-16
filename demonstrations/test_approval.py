import unittest

from approval import decide


class ApprovalTests(unittest.TestCase):
    def setUp(self):
        self.reviewers = {"actor-a", "actor-b"}

    def test_eligible_second_actor_can_approve(self):
        self.assertEqual(decide("actor-a", "actor-b", self.reviewers), "approved")

    def test_eligible_requester_cannot_self_approve(self):
        self.assertEqual(
            decide("actor-a", "actor-a", self.reviewers), "denied_same_actor"
        )

    def test_distinct_ineligible_actor_cannot_approve(self):
        self.assertEqual(
            decide("actor-a", "actor-c", self.reviewers), "denied_ineligible_reviewer"
        )
