import sys
import requests

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 github_activity.py <username>")
        return

    username = sys.argv[1]
    url = f"https://api.github.com/users/{username}/events"
    headers = {"User-Agent": "Roadmap-CLI-App"}

    try:
        response = requests.get(url, headers=headers)

        if response.status_code == 404:
            print("User not found.")
            return

        response.raise_for_status()
        events = response.json()

        if not events:
            print(f"No recent activity for {username}")
            return

        print(f"Output for {username}:")
        for event in events[:10]:
            repo = event["repo"]["name"]
            e_type = event["type"].replace("Event", "")
            print(f" - {e_type} in {repo}")

    except Exception as e:
        print(f"Something went wrong: {e}")

if __name__ == "__main__":
    main()
