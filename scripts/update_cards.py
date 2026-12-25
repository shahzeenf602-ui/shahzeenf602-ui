#!/usr/bin/env python3
"""Refresh stats, language, milestone and activity cards from the GitHub GraphQL API.

Needs GITHUB_TOKEN (GitHub Actions provides it). Standard library only.
If any request fails the script exits non-zero and leaves the old cards in place.
"""
import datetime as dt
import json
import os
import pathlib
import urllib.request

import cards

USER = os.environ.get("GH_USER", "shahzeenf602-ui")
ASSETS = pathlib.Path(__file__).resolve().parent.parent / "assets"
LEVELS = {"NONE": 0, "FIRST_QUARTILE": 1, "SECOND_QUARTILE": 2, "THIRD_QUARTILE": 3, "FOURTH_QUARTILE": 4}
QUERY = """
query($login:String!, $after:String) {
  user(login:$login) {
    followers { totalCount }
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      contributionCalendar { totalContributions weeks { contributionDays { date contributionLevel } } }
    }
    repositories(ownerAffiliations:OWNER, privacy:PUBLIC, isFork:false, first:100, after:$after) {
      totalCount
      pageInfo { hasNextPage endCursor }
      nodes { name stargazerCount languages(first:20) { edges { size node { name } } } }
    }
  }
}
"""


def query(after=None):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": USER, "after": after}}).encode(),
        headers={"Authorization": "bearer " + os.environ["GITHUB_TOKEN"], "User-Agent": USER},
    )
    with urllib.request.urlopen(req, timeout=30) as res:
        out = json.load(res)
    if out.get("errors"):
        raise SystemExit(f"GraphQL error: {out['errors']}")
    return out["data"]["user"]


def main():
    user = query()
    repos, page = [], user["repositories"]
    while True:
        repos += page["nodes"]
        if not page["pageInfo"]["hasNextPage"]:
            break
        page = query(page["pageInfo"]["endCursor"])["repositories"]

    langs = {}
    for repo in repos:
        if repo["name"].lower() == USER.lower():  # the profile repo itself
            continue
        for e in repo["languages"]["edges"]:
            name = e["node"]["name"]
            if name != "Jupyter Notebook":  # notebook outputs would swamp real source code
                langs[name] = langs.get(name, 0) + e["size"]

    cc = user["contributionsCollection"]
    cal = cc["contributionCalendar"]
    days = [[d["date"], LEVELS[d["contributionLevel"]]] for w in cal["weeks"] for d in w["contributionDays"]]
    active = sum(1 for _, lv in days if lv)
    stars = sum(r["stargazerCount"] for r in repos)
    today = dt.date.today().strftime("%d %b %Y")
    total_repos = user["repositories"]["totalCount"]

    data = {
        "note": f"updated {today}",
        "tiles": [
            (cal["totalContributions"], "Contributions, last 12 months"),
            (cc["totalCommitContributions"], "Commits, last 12 months"),
            (cc["totalPullRequestContributions"], "Pull requests, last 12 months"),
            (total_repos, "Public repositories"),
            (user["followers"]["totalCount"], "Followers"),
            (stars, "Stars earned"),
        ],
        "langs": langs,
        "lang_note": "public source repos · notebooks excluded",
        "milestones": [
            (f"{active} days", "Active days", "in the last 12 months"),
            (f"{total_repos} repos", "Public work", "excluding forks"),
            (f"{len(langs)} languages", "Code breadth", "across public repos"),
            ("Liveness", "Security prototype", "HMAC-chained audit log"),
        ],
        "days": days,
        "activity_note": f"{cal['totalContributions']} contributions in the last 12 months",
    }
    rendered = {name: getattr(cards, name)(data) for name in ("stats", "langs", "trophies", "activity")}
    for name, text in rendered.items():
        (ASSETS / f"{name}.svg").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
