"""Render dark and light contribution stats cards for the profile README.

Reads the public contribution calendar through the GitHub GraphQL API
(it includes private contribution counts when the profile opts in) and
writes two SVGs into the output directory. Standard library only.
"""
import datetime as dt
import json
import os
import sys
import urllib.request

USER = os.environ.get("GH_USER", "akashkore5")
TOKEN = os.environ["GITHUB_TOKEN"]
OUT = sys.argv[1] if len(sys.argv) > 1 else "dist"


def gql(query, variables):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query, "variables": variables}).encode(),
        headers={"Authorization": f"bearer {TOKEN}", "User-Agent": "profile-stats"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        body = json.load(r)
    if body.get("errors"):
        raise SystemExit(body["errors"])
    return body["data"]["user"]


def year_total(year):
    q = """query($u:String!,$f:DateTime!,$t:DateTime!){user(login:$u){
      contributionsCollection(from:$f,to:$t){contributionCalendar{totalContributions}}}}"""
    d = gql(q, {"u": USER, "f": f"{year}-01-01T00:00:00Z", "t": f"{year}-12-31T23:59:59Z"})
    return d["contributionsCollection"]["contributionCalendar"]["totalContributions"]


def main():
    meta = gql(
        """query($u:String!){user(login:$u){createdAt
          contributionsCollection{contributionYears totalCommitContributions
            totalPullRequestContributions restrictedContributionsCount
            contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}}}""",
        {"u": USER},
    )
    cc = meta["contributionsCollection"]
    days = [d for w in cc["contributionCalendar"]["weeks"] for d in w["contributionDays"]]
    days.sort(key=lambda d: d["date"])
    counts = [d["contributionCount"] for d in days]

    # Current streak: today may still be empty without breaking it.
    i = len(counts) - 1
    if counts and counts[i] == 0:
        i -= 1
    current = 0
    while i >= 0 and counts[i] > 0:
        current += 1
        i -= 1
    longest = run = 0
    for c in counts:
        run = run + 1 if c > 0 else 0
        longest = max(longest, run)
    active_days = sum(1 for c in counts if c > 0)

    all_time = sum(year_total(y) for y in cc["contributionYears"])
    last_year = cc["contributionCalendar"]["totalContributions"]

    # Weekly totals for the sparkline (last 52 weeks).
    weeks = [sum(d["contributionCount"] for d in w["contributionDays"]) for w in cc["contributionCalendar"]["weeks"]][-52:]

    stats = [
        (f"{last_year:,}", "contributions, last 12 months"),
        (f"{all_time:,}", "contributions, all time"),
        (f"{active_days}", "active days, last 12 months"),
        (f"{longest} days", "longest streak"),
    ]
    os.makedirs(OUT, exist_ok=True)
    stamp = dt.datetime.now(dt.timezone.utc).strftime("%d %b %Y")
    for name, pal in PALETTES.items():
        with open(os.path.join(OUT, f"stats-{name}.svg"), "w") as f:
            f.write(render(stats, weeks, pal, stamp))


PALETTES = {
    "dark": dict(bg1="#0a1222", bg2="#0f2a47", border="#1e3a5f", value="#f8fafc", label="#94a3b8",
                 accent="#2dd4bf", bar="#2dd4bf", empty="#1e293b", title="#5eead4"),
    "light": dict(bg1="#ffffff", bg2="#f1f5f9", border="#d0d7de", value="#0f172a", label="#57606a",
                  accent="#0f766e", bar="#0f766e", empty="#e2e8f0", title="#0f766e"),
}


def render(stats, weeks, p, stamp):
    w, h = 900, 230
    col = (w - 80) / len(stats)
    cells = []
    for i, (val, label) in enumerate(stats):
        x = 40 + col * i + col / 2
        cells.append(
            f'<text x="{x:.0f}" y="96" text-anchor="middle" class="v">{val}</text>'
            f'<text x="{x:.0f}" y="122" text-anchor="middle" class="l">{label}</text>'
        )
    peak = max(weeks) or 1
    bw, gap, base, maxh = 13, 2.5, 200, 52
    sx = (w - len(weeks) * (bw + gap)) / 2
    bars = []
    for i, c in enumerate(weeks):
        bh = max(3, c / peak * maxh)
        fill = p["bar"] if c else p["empty"]
        op = 0.35 + 0.65 * (c / peak) if c else 1
        bars.append(
            f'<rect x="{sx + i * (bw + gap):.1f}" y="{base - bh:.1f}" width="{bw}" height="{bh:.1f}" rx="2" '
            f'fill="{fill}" fill-opacity="{op:.2f}"/>'
        )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="GitHub contribution stats for {USER}">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{p["bg1"]}"/><stop offset="1" stop-color="{p["bg2"]}"/></linearGradient>
<style>
.t{{font:600 14px 'SFMono-Regular',Menlo,Consolas,monospace;fill:{p["title"]}}}
.s{{font:400 12px 'Segoe UI','Helvetica Neue',Arial,sans-serif;fill:{p["label"]}}}
.v{{font:700 34px 'Segoe UI','Helvetica Neue',Arial,sans-serif;fill:{p["value"]}}}
.l{{font:400 13px 'Segoe UI','Helvetica Neue',Arial,sans-serif;fill:{p["label"]}}}
</style></defs>
<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="12" fill="url(#g)" stroke="{p["border"]}"/>
<text x="40" y="40" class="t">// contribution activity</text>
<text x="{w - 40}" y="40" text-anchor="end" class="s">weekly, last 12 months · updated {stamp}</text>
{"".join(cells)}
{"".join(bars)}
</svg>'''


if __name__ == "__main__":
    main()
