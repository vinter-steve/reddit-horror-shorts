
import json
from pathlib import Path

STORY_FILE = Path("stories/approved_stories.json")

def load_stories():
    with open(STORY_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)
    return data.get("stories", [])

def main():
    stories = load_stories()

    if not stories:
        print("No approved stories available yet.")
        print("Add a story with the required permissions first.")
        return

    print(f"Found {len(stories)} approved stories.")
    print("Story queue is ready for the video generator.")

if __name__ == "__main__":
    main()
