import praw
import os
from dotenv import load_dotenv

load_dotenv()

def post_to_reddit(title, body):
    reddit = praw.Reddit(
        client_id=os.getenv("REDDIT_CLIENT_ID"),
        client_secret=os.getenv("REDDIT_CLIENT_SECRET"),
        username=os.getenv("REDDIT_USERNAME"),
        password=os.getenv("REDDIT_PASSWORD"),
        user_agent=os.getenv("REDDIT_USER_AGENT")
    )

    subreddit_name = os.getenv("SUBREDDIT_NAME", "test")
    subreddit = reddit.subreddit(subreddit_name)

    try:
        submission = subreddit.submit(title, selftext=body)
        return f"Posted to Reddit: {submission.url}"
    
    except Exception as e:
        print(f"Error posting to Reddit: {e}")
        return None