import sys
import requests
def get_user_activity(username):
        user_url = f"https://api.github.com/users/{username}/events"
        response = requests.get(url=user_url, timeout = 3)
        print(f"Following are the git activities by {username}")
        if response.status_code == 200:
            events = response.json()
            # some most common events(not all)

            for event in events:
                event_type = event["type"]
                event_payload = event["payload"]
                if event_type == "PushEvent":
                    print(f"{username} pushed to {event_payload["ref"]}")
                elif event_type == "PublicEvent":
                    print(f"{username} made the reposotiory {event["repo"]["name"]} public")
                elif event_type == "CommitCommentEvent":
                    print(f"{username} {event_payload["action"]} an issue {event_payload.issue["title"]} ")
                    print(f"Description: {event_payload.comment["body"]}")
                elif event_type == "CreateEvent":
                    print(f"{username} created a new branch. Branched from {event["repo"]["name"]}.")
                    print(f"Description: {event_payload["description"]}")
                else:
                    print("Error fetching user's git activity or unavailable event type ")
    

if __name__ == "__main__":
    if len(sys.argv) > 1 :
        get_user_activity(sys.argv[1])
    else:
        print("Please provide a github username")

