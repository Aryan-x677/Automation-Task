import gspread
from google.oauth2.service_account import Credentials


def connect_sheet():
    scopes = [
        "https://www.googleapis.com/auth/spreadsheets",
        "https://www.googleapis.com/auth/drive",
    ]
    creds = "credentials/google_service_account.json"

    credentials = Credentials.from_service_account_file(
        creds,
        scopes=scopes,
    )

    try:
        client = gspread.Client(auth=credentials)
        sheet = client.open("Reddit-Posts").sheet1

        if not sheet:
            print("Creating a new sheet...")
            sheet = client.create("Reddit-Posts").sheet1
            sheet.append_row(["Message", "Posted"])
            print("Sheet created successfully.")
        return sheet

    except Exception as e:
        print(f"Error connecting to Google Sheets: {e}")
        return None
    
def get_unposted_rows(sheet):
    try:
        all_records = sheet.get_all_records()
        unposted_rows = [record for record in all_records if record.get("Posted") != "TRUE"]
        return unposted_rows
    except Exception as e:
        print(f"Error fetching records from Google Sheets: {e}")
        return []
    
def mark_as_posted(sheet, row_number, ):
    try:
        sheet.update_cell(row_number, 3, "TRUE")
    except Exception as e:
        print(f"Error updating record in Google Sheets: {e}")



