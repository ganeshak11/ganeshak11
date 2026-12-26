"""The live numbers on the terminal card: uptime since my birthday, and GitHub's counts."""
import datetime
import json
import os
import urllib.request
import calendar

# Birthdate: January 13, 2006
BIRTHDATE = datetime.datetime(2006, 1, 13, 0, 0, 0, tzinfo=datetime.timezone.utc)


def get_uptime(birthday, now):
    # Calculate exact difference in years, months, days, hours, minutes, seconds
    years = now.year - birthday.year
    months = now.month - birthday.month
    days = now.day - birthday.day
    hours = now.hour - birthday.hour
    minutes = now.minute - birthday.minute
    seconds = now.second - birthday.second

    if seconds < 0:
        minutes -= 1
        seconds += 60
    if minutes < 0:
        hours -= 1
        minutes += 60
    if hours < 0:
        days -= 1
        hours += 24
    if days < 0:
        months -= 1
        # Get days in previous month
        prev_month = now.month - 1 if now.month > 1 else 12
        prev_year = now.year if now.month > 1 else now.year - 1
        _, days_in_prev = calendar.monthrange(prev_year, prev_month)
        days += days_in_prev
    if months < 0:
        years -= 1
        months += 12

    return years, months, days, hours, minutes, seconds


def fetch_github_stats(username):
    token = os.environ.get("GITHUB_TOKEN")
    headers = {
        "User-Agent": "ganeshak11-github-profile-readme",
        "Accept": "application/vnd.github.v3+json"
    }
    if token:
        headers["Authorization"] = f"token {token}"

    def get_json(url):
        try:
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req, timeout=10) as response:
                return json.loads(response.read().decode())
        except Exception as e:
            print(f"Error fetching {url}: {e}")
            return None

    user = get_json(f"https://api.github.com/users/{username}")
    repos = get_json(f"https://api.github.com/users/{username}/repos?per_page=100")
    commits = get_json(f"https://api.github.com/search/commits?q=author:{username}")
    if not user or not isinstance(repos, list) or not commits or "total_count" not in commits:
        return None                          # better the last numbers than wrong ones
    return {
        "commits": commits["total_count"],
        "stars": sum(repo.get("stargazers_count", 0) for repo in repos),
        "repos": user["public_repos"],
        "followers": user["followers"],
    }
