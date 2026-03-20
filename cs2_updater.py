import requests
import time
import os
from datetime import datetime

# Get the webhook URL from the environment variable we set in the workflow
DISCORD_WEBHOOK_URL = os.environ.get("https://discord.com/api/webhooks/1484578143216865393/1h5Vu703HWxrTmNgGThM9VuhzbTd9o2URwKfpCs8WokU5ycs-x1O6DGb8xkMgPOSTnnz")

if not DISCORD_WEBHOOK_URL:
    print("Error: DISCORD_WEBHOOK_URL environment variable not set.")
    exit(1)

# The website or RSS feed you want to check
# For example, we'll check a gaming news site's RSS feed.
UPDATE_SOURCE_URL = "https://www.hltv.org/rss/news" # Example: HLTV's RSS feed

# File to store the last update we saw, to avoid spamming
LAST_UPDATE_FILE = "last_update.txt"

def send_discord_message(content):
    """Sends a message to Discord using the webhook."""
    data = {
        "content": content,
        "username": "CS2 Update Bot"
    }
    try:
        response = requests.post(DISCORD_WEBHOOK_URL, json=data)
        response.raise_for_status() # Raises an error if the request failed
        print(f"Message sent successfully at {datetime.now()}")
    except requests.exceptions.RequestException as e:
        print(f"Error sending message: {e}")

def get_latest_update():
    """
    This is a placeholder function. You need to write code to actually fetch
    and parse an RSS feed or website. This is the most complex part.
    """
    # For the sake of this example, we'll simulate finding an update.
    # In reality, you would use a library like 'feedparser' to get RSS news.
    # You would then compare the latest article's link to the one stored in LAST_UPDATE_FILE.
    return "New CS2 update: Fixed some bugs and added a new case!" # Example content

def check_for_updates():
    """Main function that checks for and reports updates."""
    # Check if we have a record of the last update
    if not os.path.exists(LAST_UPDATE_FILE):
        # First time running. Just get the latest update and save it.
        latest_update = get_latest_update()
        with open(LAST_UPDATE_FILE, 'w') as f:
            f.write(latest_update)
        print(f"Initialized. Saved the first update: {latest_update}")
        return

    # Read the last update we sent
    with open(LAST_UPDATE_FILE, 'r') as f:
        last_update = f.read().strip()

    # Get the current latest update
    current_update = get_latest_update()

    # If the update is new, send it to Discord and save the new one
    if current_update != last_update:
        print("New update found! Sending...")
        send_discord_message(current_update)
        with open(LAST_UPDATE_FILE, 'w') as f:
            f.write(current_update)
    else:
        print("No new updates found.")

# --- This is the part that runs continuously ---
if __name__ == "__main__":
    print("Starting CS2 Update Monitor...")
    while True:
        check_for_updates()
        print("Waiting 30 minutes before checking again...")
        time.sleep(1800) # Wait 30 minutes (1800 seconds) before checking again
