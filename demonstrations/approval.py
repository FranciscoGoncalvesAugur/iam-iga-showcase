"""Independent synthetic approval workflow using two fictional identities."""

import json


def decide(requester, approver, approved_for_review):
    if requester == approver:
        return "denied_same_actor"
    if approver not in approved_for_review:
        return "denied_ineligible_reviewer"
    return "approved"


if __name__ == "__main__":
    reviewers = {"actor-a", "actor-b"}
    examples = [
        ("actor-a", "actor-b"),
        ("actor-a", "actor-a"),
        ("actor-a", "actor-c"),
    ]
    print(json.dumps([
        {"requester": requester, "approver": approver,
         "decision": decide(requester, approver, reviewers)}
        for requester, approver in examples
    ], indent=2))
