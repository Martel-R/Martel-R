#!/usr/bin/env python3
"""Query live GitHub GraphQL engineering metrics for @Martel-R."""

from __future__ import annotations

import json
import os
import sys
import urllib.request

QUERY = """
query {
  viewer {
    login
    name
    createdAt
    repositories(first: 100, ownerAffiliations: OWNER, isFork: false) {
      totalCount
    }
    contributionsCollection {
      contributionCalendar {
        totalContributions
      }
    }
  }
}
"""


def main() -> int:
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        print("Set GITHUB_TOKEN to query live GraphQL profile metrics.", file=sys.stderr)
        return 1

    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY}).encode("utf-8"),
        method="POST",
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
        },
    )
    with urllib.request.urlopen(req) as resp:
        payload = json.loads(resp.read().decode("utf-8"))

    viewer = payload["data"]["viewer"]
    print(
        json.dumps(
            {
                "login": viewer["login"],
                "name": viewer["name"],
                "member_since": viewer["createdAt"][:4],
                "owned_non_fork_repos": viewer["repositories"]["totalCount"],
                "contributions_last_12m": viewer["contributionsCollection"]["contributionCalendar"][
                    "totalContributions"
                ],
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
