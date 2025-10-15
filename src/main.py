from google_sheets import connect_sheet, get_unposted_rows, mark_as_posted
from Reddit_api import post_to_reddit
import time
import dotenv
import os

def main():
    sheet = connect_sheet()

    if not sheet:
        print("Failed to connect to Google Sheets.")
        return
    
    unposted_rows = get_unposted_rows(sheet)
    if not unposted_rows:
        print("No unposted rows found.")
        return
    
    for index, row in enumerate(unposted_rows, start=2):
        message = row.get("Body")
        if message:
            try:
                response = post_to_reddit("Automated Post", message)
                print(f"Posted to Reddit: {response}")
                mark_as_posted(sheet, index)
                time.sleep(2)
            except Exception as e:
                print(f"Failed to post message: {e}")
        else:
            print(f"No message found in row {index}")


if __name__ == "__main__":
    while True:
        main()
        print("Waiting for the next cycle...")
        time.sleep(300)  # Wait for 5 minutes before checking again